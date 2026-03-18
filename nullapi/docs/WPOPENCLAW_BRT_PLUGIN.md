# WpOpenClaw BRT Plugin — Pseudocode Architecture

> **Status:** Design draft
> **Target:** WordPress plugin integrating .solace verification into WpOpenClaw AI agent framework
> **Depends on:** `docs/SOLACE_INJECTION_DEFENCE.md`, `docs/SOLACE_FORMAT.md`

---

## Overview

A WordPress plugin that gives WpOpenClaw AI agents access to BRT's
tamper-evident .solace verification layer. The agent can query anchored
knowledge, verify chain integrity, and reason within a hash-linked
substrate that resists prompt injection.

## Architecture: Three Layers

```
┌─────────────────────────────────────────┐
│  WordPress Admin Panel                  │
│  - Chain management UI                  │
│  - Upload/anchor .solace files          │
│  - Integrity dashboard                  │
├─────────────────────────────────────────┤
│  SolaceEnvironment (PHP)                │
│  - Parse .solace blocks                 │
│  - Verify SHA256 chain linkage          │
│  - Query by chain_id, field, hash       │
│  - Zero-port: no external network calls │
├─────────────────────────────────────────┤
│  WpOpenClaw Agent Hook                  │
│  - Pre-prompt: inject verified context  │
│  - Post-response: verify no drift       │
│  - Audit log: chain every interaction   │
└─────────────────────────────────────────┘
```

## Pseudocode

### 1. SolaceBlock (PHP)

```php
class SolaceBlock {
    public string $filename;
    public string $hash;
    public string $chain_id;
    public ?string $prev_hash;
    public array $fields;       // key => value pairs
    public string $timestamp;

    public static function parse(string $raw_block): self {
        // Extract between -----BEGIN SOLACE LOG BLOCK-----
        //             and -----END SOLACE LOG BLOCK-----
        // Parse: Filename, Hash (SHA256), Chain ID, PREV_HASH
        // Parse: [KEY] :: VALUE pairs into $fields
        $block = new self();

        preg_match('/Filename:\s*(.+)/', $raw_block, $m);
        $block->filename = trim($m[1]);

        preg_match('/Hash \(SHA256\):\s*([a-f0-9]{64})/', $raw_block, $m);
        $block->hash = $m[1];

        preg_match('/Chain ID:\s*(.+)/', $raw_block, $m);
        $block->chain_id = trim($m[1]);

        preg_match('/PREV_HASH:\s*([a-f0-9]{64})/', $raw_block, $m);
        $block->prev_hash = $m[1] ?? null;

        // Parse field pairs: [KEY] :: VALUE
        preg_match_all('/\[(\w+)\]\s*::\s*(.+)/', $raw_block, $matches, PREG_SET_ORDER);
        foreach ($matches as $match) {
            $block->fields[trim($match[1])] = trim($match[2]);
        }

        return $block;
    }

    public function verify(): bool {
        // Recompute hash from block content (excluding the hash line itself)
        // Compare against stored $this->hash
        $content = $this->canonical_content();
        $computed = hash('sha256', $content);
        return $computed === $this->hash;
    }

    private function canonical_content(): string {
        // Reconstruct the hashable payload in deterministic order:
        // filename + chain_id + prev_hash + sorted fields
        $parts = [$this->filename, $this->chain_id];
        if ($this->prev_hash) $parts[] = $this->prev_hash;
        ksort($this->fields);
        foreach ($this->fields as $k => $v) {
            $parts[] = "$k=$v";
        }
        return implode("\n", $parts);
    }
}
```

### 2. SolaceChain (PHP)

```php
class SolaceChain {
    /** @var SolaceBlock[] */
    private array $blocks = [];

    public static function load(string $filepath): self {
        $chain = new self();
        $raw = file_get_contents($filepath);

        // Split on block delimiters
        $raw_blocks = preg_split(
            '/-----END SOLACE LOG BLOCK-----/',
            $raw
        );

        foreach ($raw_blocks as $raw_block) {
            if (str_contains($raw_block, '-----BEGIN SOLACE LOG BLOCK-----')) {
                $chain->blocks[] = SolaceBlock::parse($raw_block);
            }
        }

        return $chain;
    }

    public function verify(): array {
        $errors = [];

        for ($i = 0; $i < count($this->blocks); $i++) {
            $block = $this->blocks[$i];

            // Verify individual block hash
            if (!$block->verify()) {
                $errors[] = "Block {$i}: hash mismatch (tampered?)";
            }

            // Verify chain linkage (block N's prev_hash = block N-1's hash)
            if ($i > 0 && $block->prev_hash !== $this->blocks[$i-1]->hash) {
                $errors[] = "Block {$i}: chain break (prev_hash mismatch)";
            }
        }

        return ['valid' => empty($errors), 'errors' => $errors];
    }

    public function query(string $field, string $value): array {
        // Find blocks where $field matches $value
        return array_filter($this->blocks, function($block) use ($field, $value) {
            return ($block->fields[$field] ?? null) === $value;
        });
    }

    public function latest(): ?SolaceBlock {
        return end($this->blocks) ?: null;
    }
}
```

### 3. SolaceEnvironment — The Zero-Port Layer

```php
class SolaceEnvironment {
    private array $chains = [];    // chain_id => SolaceChain
    private string $storage_dir;

    public function __construct(string $storage_dir) {
        $this->storage_dir = $storage_dir;
        // Zero-port: no constructor calls to external services
        // All data is local filesystem only
    }

    public function load_all(): void {
        // Scan storage directory for .solace files
        foreach (glob("{$this->storage_dir}/*.solace") as $file) {
            $chain = SolaceChain::load($file);
            $this->chains[basename($file, '.solace')] = $chain;
        }
    }

    public function verify_all(): array {
        $results = [];
        foreach ($this->chains as $name => $chain) {
            $results[$name] = $chain->verify();
        }
        return $results;
    }

    public function query_across_chains(string $field, string $value): array {
        $results = [];
        foreach ($this->chains as $name => $chain) {
            $matches = $chain->query($field, $value);
            if (!empty($matches)) {
                $results[$name] = $matches;
            }
        }
        return $results;
    }

    // Build context string for LLM prompt injection
    // This is the key method — it constructs verified context
    public function build_verified_context(string $topic): string {
        $relevant = $this->query_across_chains('CATEGORY', $topic);

        $context_lines = ["[SOLACE-VERIFIED CONTEXT — integrity: PASS]"];

        foreach ($relevant as $chain_name => $blocks) {
            foreach ($blocks as $block) {
                $status = $block->fields['STATUS'] ?? 'UNKNOWN';
                $desc = $block->fields['DESCRIPTION'] ?? $block->filename;
                $context_lines[] = "- [{$status}] {$desc} (chain: {$chain_name})";
            }
        }

        $context_lines[] = "[END SOLACE CONTEXT — " . count($relevant) . " chains verified]";

        return implode("\n", $context_lines);
    }
}
```

### 4. WordPress Plugin Hook

```php
/**
 * Plugin Name: WpOpenClaw BRT Solace
 * Description: Tamper-evident .solace verification for WpOpenClaw AI agents
 * Version: 0.1.0
 */

// Register with WpOpenClaw agent framework
add_filter('wpopenclaw_pre_prompt', function(string $prompt, array $context) {
    $env = new SolaceEnvironment(WPOC_SOLACE_DIR);
    $env->load_all();

    // Verify chain integrity before injecting context
    $integrity = $env->verify_all();
    $all_valid = !array_filter($integrity, fn($r) => !$r['valid']);

    if (!$all_valid) {
        // Chain broken — do NOT inject unverified context
        error_log('SOLACE: Chain integrity failure — refusing to inject context');
        return $prompt . "\n\n[WARNING: Knowledge base integrity check failed. " .
               "Responding from general knowledge only.]";
    }

    // Extract topic from user query (simple keyword match for now)
    $topic = extract_topic($prompt);  // cosmology, quantum_gravity, etc.
    $verified_context = $env->build_verified_context($topic);

    return $prompt . "\n\n" . $verified_context;
}, 10, 2);

// Post-response audit: chain the interaction
add_action('wpopenclaw_post_response', function(string $response, array $meta) {
    $chain = new SolaceChain();
    // Append interaction block to audit chain
    $chain->add('interaction_' . time() . '.solace', [
        'EVENT' => 'AGENT_RESPONSE',
        'TIMESTAMP' => gmdate('c'),
        'QUERY_HASH' => hash('sha256', $meta['query']),
        'RESPONSE_HASH' => hash('sha256', $response),
        'CHAINS_VERIFIED' => $meta['chains_verified'] ? 'YES' : 'NO',
        'TOPIC' => $meta['topic'],
    ]);
    $chain->save(WPOC_SOLACE_DIR . '/audit.solace');
}, 10, 2);

// Admin page for chain management
add_action('admin_menu', function() {
    add_submenu_page(
        'wpopenclaw',
        'Solace Chain Manager',
        'Solace Chains',
        'manage_options',
        'wpoc-solace',
        'render_solace_admin'
    );
});

function render_solace_admin() {
    $env = new SolaceEnvironment(WPOC_SOLACE_DIR);
    $env->load_all();
    $integrity = $env->verify_all();

    // Render: chain list, integrity status, upload form
    // Each chain shows: block count, last hash, PASS/FAIL badge
    // Upload form: accepts .solace files, validates before storing
    echo '<div class="wrap">';
    echo '<h1>Solace Chain Integrity Dashboard</h1>';

    foreach ($integrity as $name => $result) {
        $badge = $result['valid'] ? '✓ VALID' : '✗ BROKEN';
        $color = $result['valid'] ? 'green' : 'red';
        echo "<div style='border-left:4px solid {$color};padding:8px;margin:8px 0'>";
        echo "<strong>{$name}</strong> — {$badge}";
        if (!empty($result['errors'])) {
            echo '<ul>';
            foreach ($result['errors'] as $err) echo "<li>{$err}</li>";
            echo '</ul>';
        }
        echo '</div>';
    }

    echo '</div>';
}
```

## Security Properties

1. **Zero-port:** SolaceEnvironment never makes network calls. All data is local.
   The LLM sees only hash-verified content from the local filesystem.

2. **Tamper detection:** If any block is modified, the hash breaks. If a block
   is injected or removed, the chain linkage breaks. The agent refuses to inject
   unverified context.

3. **Audit trail:** Every agent interaction is chained with SHA256 hashes of
   both the query and response. Drift detection over time.

4. **Topic scoping:** The agent only receives context relevant to the detected
   topic, reducing attack surface for injection via irrelevant context flooding.

## Next Steps

- [ ] Implement SolaceBlock::canonical_content() to match Python's hash scheme exactly
- [ ] Add Merkle tree for O(log n) verification of large chains
- [ ] WordPress admin: drag-and-drop .solace upload with auto-validation
- [ ] WpOpenClaw hook: streaming response with real-time chain verification
- [ ] PHPUnit test suite mirroring Python's solace verification tests

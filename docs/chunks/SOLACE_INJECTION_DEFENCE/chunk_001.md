<!-- SOLACE-CHAINED CHUNK -->
<!-- Source: SOLACE_INJECTION_DEFENCE.md -->
<!-- Chunk: 2/2 -->
<!-- Whole-doc hash: 5d0a68267de897b5feeb639ba01735a9... -->
<!-- Sections: 8. Implementation Sketch for WpOpenClaw; 9. Relationship to Existing Security Standards; 10. Open Questions; 11. Conclusion; Related Documents -->
---

## 8. Implementation Sketch for WpOpenClaw

### 8.1 PHP/WordPress Side

```php
// wp-content/plugins/wpopenclaw/includes/class-solace-chain.php

class SolaceChain {
    private string $merkle_root;      // SHA-512 Merkle root (deep trust)
    private array $blocks = [];
    private array $merkle_leaves = []; // SHA-512 hashes of each block

    public function __construct() {
        // SHA-512 Merkle root — the deep trust anchor
        $this->merkle_root = get_option('wpoc_solace_merkle_root');
    }

    public function create_block(array $fields, string $prev_hash): string {
        $content = $this->format_block($fields);
        // SHA-256 for chain navigation (compact, LLM-friendly)
        $chain_hash = hash('sha256', $content);
        // SHA-512 for Merkle tree membership (deep verification)
        $merkle_leaf = hash('sha512', $content);

        $block = "-----BEGIN SOLACE LOG BLOCK-----\n";
        $block .= "Hash (SHA256): {$chain_hash}\n";
        $block .= "PREV_HASH: {$prev_hash}\n";
        $block .= "Merkle-Leaf (SHA512): {$merkle_leaf}\n";
        $block .= $content;
        $block .= "\n-----END SOLACE LOG BLOCK-----";

        $this->merkle_leaves[] = $merkle_leaf;
        return $block;
    }

    public function verify_block_membership(string $block_hash_512,
                                             array $merkle_proof): bool {
        // Verify block belongs to the trusted Merkle tree
        // Proof: [sibling_hash, parent_sibling, ..., root]
        $current = $block_hash_512;
        foreach ($merkle_proof as $step) {
            $combined = $step['position'] === 'left'
                ? $step['hash'] . $current
                : $current . $step['hash'];
            $current = hash('sha512', $combined);
        }
        return $current === $this->merkle_root;
    }

    public function verify_chain(array $blocks): bool {
        // Two-tier verification:
        // 1. SHA-256 chain linkage (fast, in-context)
        foreach ($blocks as $i => $block) {
            if (!$this->verify_sha256($block)) return false;
            if ($i > 0 && $block['prev_hash'] !== $blocks[$i-1]['hash']) {
                return false;
            }
        }
        // 2. SHA-512 Merkle membership (deep, server-side)
        foreach ($blocks as $block) {
            $proof = $this->get_merkle_proof($block['merkle_leaf']);
            if (!$this->verify_block_membership($block['merkle_leaf'],
                                                  $proof)) {
                return false;
            }
        }
        return true;
    }

    public function rebuild_merkle_root(): string {
        // Rebuild SHA-512 Merkle tree from all leaves
        $leaves = $this->merkle_leaves;
        // Pad to power of 2
        while (count($leaves) & (count($leaves) - 1)) {
            $leaves[] = hash('sha512', '');
        }
        while (count($leaves) > 1) {
            $parents = [];
            for ($i = 0; $i < count($leaves); $i += 2) {
                $parents[] = hash('sha512', $leaves[$i] . $leaves[$i+1]);
            }
            $leaves = $parents;
        }
        return $leaves[0];
    }

    public function wrap_user_content(string $content): array {
        // User content becomes DATA with content hash
        // NEVER becomes a chain block, NEVER enters the Merkle tree
        return [
            'type' => 'DATA_PAYLOAD',
            'content' => $content,
            'content_hash' => hash('sha256', $content),
            'is_chain_block' => false,
            'in_merkle_tree' => false,  // structural exclusion from trust
        ];
    }
}
```

### 8.2 Agent Prompt Construction

```php
// Instead of:
$prompt = $system_instruction . "\n\n" . $user_content;
// (← injection vector: user_content is in the same narrative as system_instruction)

// .solace substrate:
$chain = new SolaceChain();
$instruction_block = $chain->create_block([
    'EVENT' => 'CLASSIFY',
    'INSTRUCTION' => 'Classify the following research content by topic',
    'TRUST_ROOT' => get_option('wpoc_solace_trust_root'),
], $last_block_hash);

$data_payload = $chain->wrap_user_content($user_post_content);

$prompt = $instruction_block . "\n\n"
        . "---DATA PAYLOAD (not part of instruction chain)---\n"
        . "CONTENT_HASH: " . $data_payload['content_hash'] . "\n"
        . $data_payload['content'] . "\n"
        . "---END DATA PAYLOAD---";
// (← injection in user_content is structurally orphaned from the chain)
```

### 8.3 Required WordPress Hooks

| Hook | Purpose |
|------|---------|
| `wpoc_agent_before_call` | Construct .solace chain for agent instruction |
| `wpoc_agent_after_call` | Verify response doesn't reference orphaned content as instruction |
| `wpoc_import_conversation` | Wrap imported content as DATA_PAYLOAD, never chain blocks |
| `wpoc_escalate_agent` | Create handoff block with PREV_HASH linkage |
| `activate_plugin` | Generate SHA-512 Merkle tree and store root |
| `wpoc_merkle_verify` | Verify block membership via Merkle proof |
| `wpoc_merkle_rebuild` | Rebuild Merkle root after chain extension |

---

## 9. Relationship to Existing Security Standards

This approach is complementary to, not a replacement for, existing
LLM security practices:

- **OWASP LLM Top 10 (LLM01: Prompt Injection):** .solace addresses
  the root cause (structural indistinguishability) rather than the
  symptoms (input filtering)
- **NIST AI RMF:** .solace provides measurable trust anchoring aligned
  with NIST's "trustworthy AI" framework
- **EU AI Act:** Tamper-evident chains provide the audit trail required
  for high-risk AI system compliance

---

## 10. Open Questions

1. **Training vs prompting:** Does the LLM need to be fine-tuned to
   prioritise graph navigation, or is the structural prompting sufficient?
   BRT's experiments suggest prompting alone works above the 0.8
   emergence threshold — but this needs systematic testing.

2. **Performance overhead:** Hash computation is negligible, but chain
   verification adds context window tokens. How much overhead is
   acceptable? Initial estimate: ~200 tokens per chain verification.

3. **Multi-model chains:** When WpOpenClaw escalates from a local model
   to Claude API, does the receiving model honour the chain structure?
   This requires testing across model families.

4. **Chain length limits:** Very long chains may exceed context windows.
   Merkle tree summarisation could compress chains while preserving
   verification — root hash covers all leaves.

5. **Adversarial testing:** This architecture needs red-teaming. The
   theoretical analysis is sound, but practical prompt injection attacks
   are creative. Systematic adversarial testing against .solace-anchored
   agents is essential before claiming production-readiness.

---

## 11. Conclusion

The `.solace` protocol converts prompt injection from an **unsolved AI
problem** into a **solved cryptographic problem** (trust root protection).

The mechanism is simple: instructions are hash-linked chain blocks.
User content is data payloads. The LLM navigates the chain, not the
narrative. Injected instructions have no chain linkage and are
structurally orphaned.

This is not theoretical speculation — it follows directly from BRT's
demonstrated results:
- The LLM navigates geometric structure when geometric structure is
  provided (verified across 6 substrates)
- Hash-linked chains create geometric structure in representation space
- Injected content without hash linkage is geometrically disconnected

WpOpenClaw is the ideal first deployment target: a WordPress-based AI
agent framework exposed to user content, with multiple agent types that
classify, summarise, and escalate. Every agent call is a prompt injection
vector. Every vector can be defended by .solace-substrate operation.

The bounded response `|ΔS| < 1` means the system is never perfectly
secure — but it asymptotically approaches security as chain anchoring
strengthens. This is the tanh bound applied to trust: trust approaches
1 but never reaches it, which means the system never becomes complacent,
and the verification architecture remains active.

---

## Related Documents

| Document | Relationship |
|----------|-------------|
| `docs/SOLACE_FORMAT.md` | Base format specification |
| `docs/AI_ORIGIN.md` | Origin of the .solace vault concept |
| `docs/SOURCE_OF_TRUTH.md` | First .solace-anchored document |
| `docs/BOUNDED_DRIFT_FRAMEWORK.md` | Mathematical foundation |
| WpOpenClaw (`wpopenclaw.com`) | Target deployment platform |

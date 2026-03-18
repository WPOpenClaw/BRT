# Connecting BRT to WPOpenClaw

Step-by-step guide for running BRT alongside WPOpenClaw on the same machine.

## Prerequisites

- Both repos cloned on the same machine (e.g., `~/BRT` and `~/WPOpenClaw`)
- Each system installed via its own installer
- Ollama running with at least one model

## Setup

### 1. Run Each System's Installer

Each system manages its own dependencies. Run them separately:

```bash
# BRT
cd ~/BRT && ./installer.sh --auto

# WPOpenClaw
cd ~/WPOpenClaw
# Use WPOpenClaw's own install method (Docker-based)
docker compose up -d
```

### 2. Run the Bridge Installer

```bash
cd ~/BRT
bash bridge/install-bridge.sh
```

This will:
- Detect all installed systems
- Write bridge config to `bridge/.env.bridge`
- Register the BRT OpenClaw plugin (if OpenClaw is installed)

### 3. Start BRT API

```bash
cd ~/BRT
npm run dev:full    # Starts Express API (:3001) + React frontend (:3000)
```

### 4. Add BRT Proxy to WPOpenClaw Gateway

Copy the proxy configuration into WPOpenClaw's web server config:

```bash
# If WPOpenClaw uses nginx:
cp ~/BRT/bridge/wpopenclaw-proxy.conf /path/to/wpopenclaw/nginx/conf.d/brt.conf

# Then reload nginx inside the Docker container:
docker exec wpopenclaw-nginx nginx -s reload
```

Or if WPOpenClaw uses a Node.js gateway, add these routes:

```javascript
// In WPOpenClaw's gateway config:
app.use('/brt', createProxyMiddleware({
  target: 'http://localhost:3001/api',
  changeOrigin: true,
  pathRewrite: { '^/brt': '' },
}));
```

### 5. Verify

```bash
bash ~/BRT/bridge/bridge-status.sh
```

Expected output:
```
  [UP]   BRT API       (HTTP 200)
  [UP]   BRT Frontend  (HTTP 200)
  [UP]   Ollama        (HTTP 200)
  [UP]   WPOpenClaw    (HTTP 200)
```

## Integration Points

### JupyterLab → BRT Pipeline

WPOpenClaw's JupyterLab can execute BRT gap scripts directly:

```python
# In a JupyterLab notebook:
import subprocess
result = subprocess.run(
    ['python', '/root/BRT/gap37_lie_algebra.py'],
    capture_output=True, text=True
)
print(result.stdout)
```

Or run the full pipeline:
```python
subprocess.run(['python', '/root/BRT/scripts/run_pipeline.py', '--tier', 'light'])
```

### Math Agents → BRT API

WPOpenClaw's math agents can call BRT endpoints:

```php
// In WPOpenClaw's math agent PHP:
$response = wp_remote_get('http://localhost:3001/api/results');
$results = json_decode(wp_remote_retrieve_body($response));

// Verify a solace chain:
$verify = wp_remote_post('http://localhost:3001/api/verify', [
    'body' => json_encode($solace_data),
    'headers' => ['Content-Type' => 'application/json'],
]);
```

### SSE Live Updates

Subscribe to BRT pipeline results in real-time:

```javascript
// In WPOpenClaw's frontend:
const source = new EventSource('http://localhost:3001/api/results/stream');
source.onmessage = (event) => {
  const data = JSON.parse(event.data);
  if (data.type === 'updated') {
    console.log(`Pipeline result updated: ${data.name}`);
    // Refresh dashboard widget
  }
};
```

### Ollama Substrate

Both systems share the same Ollama instance. BRT uses it for substrate verification:

```bash
# Run BRT absorption test against the shared Ollama
python ~/BRT/scripts/ollama_absorb.py --model llama3.1
```

## Port Map

| Port  | System       | Notes |
|-------|-------------|-------|
| 3000  | BRT React    | Vite dev server |
| 3001  | BRT API      | Express + SQLite cache |
| 8080  | WPOpenClaw   | WordPress |
| 11434 | Ollama       | Shared GPU inference |
| 18789 | OpenClaw     | AI orchestrator (if installed) |

# GLB texture compatibility on iPhone (iOS 18.5), from GLB Texture Lab probes, 2026-11-13

Lab artifact: https://claude.ai/artifact/QMEtXSGaF96WD3JmJ6oRWy

| Test | Claude chat preview (Claude app + Brave) | Published artifact (Claude app + Brave) | w3schools TryIt (Safari + Brave) |
|---|---|---|---|
| `<img>` blob: | FAIL (blob-request://) | OK | OK |
| fetch(blob:) | FAIL | OK | OK |
| fetch(data:) | FAIL | FAIL | OK |
| `<img>` data: | OK | OK | OK |
| createImageBitmap(Blob) | OK | OK | OK |
| JS PNG decode (DecompressionStream) | OK | OK | OK |
| ImageDecoder (WebCodecs) | FAIL | FAIL | FAIL |
| Worker from blob: (needed by Draco/KTX2) | FAIL | OK | OK |
| Worker from data: | FAIL | FAIL | OK |
| Decode WebP / AVIF | OK | OK | OK |
| Encode WebP via canvas | no (returns PNG) | no | no |
| three.js from jsDelivr | OK | OK | OK |

three.js r170 picks ImageBitmapLoader on iOS 18 (fetch(blob:) then createImageBitmap). That is why embedded textures fail in the chat preview.

## Conclusions
- Re-encoding the textures isn't needed. The fix is in the loader: decode each image with `createImageBitmap(new Blob([bytes]))` (works in every environment tested), fall back to `<img src="data:...">`, then to the JS PNG decoder. GLB Texture Lab's `LabDecodePlugin` does this; add it to Mixmo's GLTFLoader with `loader.pluginCallbacks.unshift(...)`.
- Exporting a GLB with its images as data: URIs does NOT help plain three.js in the Claude environments, because fetch(data:) fails there.
- Draco geometry and KTX2/Basis textures can't load in the chat preview (no Workers). Avoid them in test models, or detect the failure and fall back.
- WebP can be decoded on the iPhone but not encoded there. Make WebP GLBs on the Mac/PC, or use JPEG/PNG.

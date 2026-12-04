# Troubleshooting
| Symptom | Action |
|---|---|
| Cannot sign in | Ask the teacher to check whether Google accounts and Colab are permitted. Pair with an approved account if allowed. |
| No GPU offered | Continue CPU activities. Skip image/music generation. Never promise free GPU access. |
| Installation cell still running | Wait for its completion before running model-loading cells. Check the progress indicator. |
| Imports fail after installation | Restart the Colab session, then rerun cells from the top. Avoid mixing experiments in one runtime. |
| A package baseline conflicts with the Colab image | Record the full error and runtime versions. Rehearse a corrected environment before class. Do not remove all pins blindly during the session. |
| Download fails or is rate-limited | Check school internet and access to Hugging Face/GitHub. Retry later. If an optional authentication prompt appears, ask the instructor; never paste a token into a shared notebook. |
| Upload cell has no file | Choose a file and rerun. Vision accepts images; document chatbot accepts UTF-8 TXT only. |
| CUDA out of memory | Disconnect/delete runtime and reopen only one notebook. Image generation already uses CPU offload. |
| CPU chatbot or agent is slow | Shorten prompt/output length. Use instructor demonstration for the larger agent. |
| JSON proposal rejected | Inspect the printed proposal and argument schema. Try a short task. This is a model limitation; no fake success is inserted. |
| Agent chooses wrong operation | Compare the request, printed JSON and tool output. Valid JSON does not guarantee correct intent. |
| Document bot invents information | Trust the retrieved passage over the generated answer. Ask only what the text supports. |
| Transparent PNG looks black | Open it in a viewer that displays alpha transparency or place it on a background. |
| Output disappears after disconnect | Runtime storage is temporary. Use the file pane to download files before ending the session. |

If reporting a bug, include notebook filename, failing cell, full error, Python/PyTorch versions and whether a GPU was assigned. Never include account secrets.

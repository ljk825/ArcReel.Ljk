@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"

set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"

rem ---- Program files stay on C: (project, .venv, node_modules, frontend dist) ----
rem ---- Runtime data, temp files and the SQLite database live on D: ----
set "ARCREEL_DATA_DIR=D:/ArcReel/data"
set "TEMP=D:\ArcReel\temp"
set "TMP=D:\ArcReel\temp"
set "TMPDIR=D:\ArcReel\temp"

rem ---- Use the already-installed Claude Code CLI (no managed download) ----
set "ARCREEL_CLAUDE_CLI_PATH=C:\nvm4w\nodejs\claude.cmd"

rem ---- Node 26 / pnpm live on C: too; appended so the existing Node stays first ----
set "PATH=%PATH%;C:\Users\ljk\AppData\Local\Programs\node-v26.14.0-win-x64;C:\Users\ljk\AppData\Local\Programs\pnpm"

rem ---- System proxy (Clash) for outbound model/official-service requests ----
set "HTTP_PROXY=http://127.0.0.1:7897"
set "HTTPS_PROXY=http://127.0.0.1:7897"
set "NO_PROXY=localhost,127.0.0.1,::1"

rem ---- ArcReel refuses to start when provider secrets leak in from the host ----
rem ---- shell. Configure credentials in the WebUI instead; they live in D:\ArcReel\data ----
for %%K in (
  ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN ANTHROPIC_BASE_URL ANTHROPIC_MODEL
  ANTHROPIC_DEFAULT_HAIKU_MODEL ANTHROPIC_DEFAULT_SONNET_MODEL ANTHROPIC_DEFAULT_OPUS_MODEL
  ANTHROPIC_DEFAULT_FABLE_MODEL ANTHROPIC_DEFAULT_HAIKU_MODEL_NAME
  ANTHROPIC_DEFAULT_SONNET_MODEL_NAME ANTHROPIC_DEFAULT_OPUS_MODEL_NAME
  ANTHROPIC_DEFAULT_FABLE_MODEL_NAME CLAUDE_CODE_SUBAGENT_MODEL CLAUDE_CODE_OAUTH_TOKEN
  ARK_API_KEY XAI_API_KEY GEMINI_API_KEY VIDU_API_KEY DASHSCOPE_API_KEY MINIMAX_API_KEY
  AGNES_API_KEY OPENAI_API_KEY OPENAI_BASE_URL OPENAI_ORG_ID OPENAI_PROJECT_ID
  OPENAI_CUSTOM_HEADERS GEMINI_BASE_URL GEMINI_IMAGE_MODEL GEMINI_VIDEO_MODEL
  GEMINI_IMAGE_BACKEND GEMINI_VIDEO_BACKEND GOOGLE_APPLICATION_CREDENTIALS
  VERTEX_GCS_BUCKET FILE_SERVICE_BASE_URL DEFAULT_VIDEO_PROVIDER
) do set "%%K="

echo Starting ArcReel on http://127.0.0.1:1241 ...
echo Data root: %ARCREEL_DATA_DIR%
echo Press Ctrl+C to stop.
echo.

".venv\Scripts\python.exe" -m server.app

#!/bin/bash
# 2026-12-12：研討會 W13 以 TX02（W13_1207/audio/20261207_101200_TX02.wav，9,194 秒）重轉，走分段先行（逾 600 秒、帶提示詞，asr_transcribe.sh 自動分 300 秒段）。
# 取代已停的 run_W13b_20261212.sh。開跑前已以 asr_week.sh --dry-run 確認「會轉錄」。
# 執行：runlog asr-scu-W13c bash 1151/seminar/asr/run_W13c_20261212.sh（工作目錄為倉根）
set -u
cd "$(dirname "$0")/../../.." || exit 1
T=~/Documents/NTU/1141/whisper/whisper-rt-full/whisper-realtime/tools
S=1151/seminar/asr/W13_1207; P=1151/seminar/asr/prompt-W13.txt
"$T/asr_transcribe.sh" --in "$S/audio/20261207_101200_TX02.wav" --out-prefix "$S/20261207_101200_TX02" \
  --prompt-file "$P" --max-context 224 < /dev/null || echo "轉錄回非零，照樣跑校正層看結果"
"$T/asr_week.sh" --out-dir "$S" --terms 1151/seminar/asr/terms.json --prompt "$P" --known 1151/seminar/readings/index.md \
  --files "$S/audio/20261207_101200_TX02.wav" < /dev/null

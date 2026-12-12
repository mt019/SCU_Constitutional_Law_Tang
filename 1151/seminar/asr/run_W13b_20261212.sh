#!/bin/bash
# 2026-12-12：接 run_W13_20261211.sh。研討會 W13 的 TX01 份未通過（3300 秒起標點崩落、重複 11.68%），
# 改以 TX02（10:12–12:45 六段，平均約 -38 dB，比 TX01 大約 6 dB）接成 W13_1207/audio/20261207_101200_TX02.wav 重轉。
# 先等座談會轉錄（座談_1208/run_20261212.sh）結束，跑它的校正與檢查，再轉研討會。
# 執行：runlog asr-scu-W13b bash 1151/seminar/asr/run_W13b_20261212.sh（工作目錄為倉根）
set -u
cd "$(dirname "$0")/../../.." || exit 1
T=~/Documents/NTU/1141/whisper/whisper-rt-full/whisper-realtime/tools
TERMS=1151/seminar/asr/terms.json
KNOWN=1151/seminar/asr/../readings/index.md
FORUM_PID="${FORUM_PID:-26938}"
while kill -0 "$FORUM_PID" 2>/dev/null; do sleep 30; done
FAILED=""
F=1151/seminar/asr/座談_1208
if [ -s "$F/20261208_185528_TX02.srt" ]; then
  "$T/asr_week.sh" --out-dir "$F" --terms "$TERMS" --prompt "$F/prompt.txt" \
    --files "$F/audio/20261208_185528_TX02.wav" < /dev/null || FAILED="$FAILED 座談(校正或檢查)"
else FAILED="$FAILED 座談(無srt)"; fi
S=1151/seminar/asr/W13_1207
if [ ! -s "$S/20261207_101200_TX02.srt" ]; then
  "$T/asr_transcribe.sh" --in "$S/audio/20261207_101200_TX02.wav" --out-prefix "$S/20261207_101200_TX02" \
    --prompt-file 1151/seminar/asr/prompt-W13.txt --max-context 224 < /dev/null || FAILED="$FAILED 研討會(轉錄)"
fi
"$T/asr_week.sh" --out-dir "$S" --terms "$TERMS" --prompt 1151/seminar/asr/prompt-W13.txt --known "$KNOWN" \
  --files "$S/audio/20261207_101200_TX02.wav" < /dev/null || FAILED="$FAILED 研討會(校正或檢查)"
[ -n "$FAILED" ] && { echo "未通過：$FAILED"; exit 1; }
echo "全部通過。"

#!/bin/bash
# 1151 研討會與憲法課 W13（12-07）轉錄，2026-12-11 起。沿用 run_backlog_20261124.sh。
# 研討會＝週一第 3–4 節（上午），憲法課＝週一第 7–8 節（下午），依兩份 syllabus.md。
# 憲法課取語音備忘錄（標題「東吳大學 - 城中校區 48」）。研討會上午語音備忘錄無錄音，取 DJI TX01 五段：
# MIC002–005 標頭誤記 f32、實為 s24，以 ~/Documents/NTU/柯老師稅法課錄音/scripts/dji_s24_concat.py 按 s24le 解碼接成 16 kHz 一份，放 W13_1207/.cache/。
#
# 轉錄直接呼叫 asr_transcribe.sh 並顯式傳 --max-context 224：asr_week.sh 不轉傳此參數，
# 超過一小時的輸入會被自動加 -mc 0，提示詞因而無效（稅法 1105-1-2 於 2026-11-24 因此未通過）。
# 轉完再以 asr_week.sh --files 跑校正、輸出檢查、待核清單（已有 .srt 者不重轉）。
# 已有 .srt 的週次跳過轉錄，可重跑。
#
# 執行：runlog asr-scu-backlog bash 1151/seminar/asr/run_W13_20261211.sh（工作目錄為倉根）

set -u
cd "$(dirname "$0")/../../.." || exit 1
T=~/Documents/NTU/1141/whisper/whisper-rt-full/whisper-realtime/tools
VM="$HOME/Library/Group Containers/group.com.apple.VoiceMemos.shared/Recordings"
TERMS=1151/seminar/asr/terms.json
KNOWN=1151/seminar/readings/index.md

# 前一支轉錄（別的倉的批次）還在跑就等；這台機器一次只跑一支 whisper。
wait_idle() {
  # 2026-12-04：別的 session 連續起短段重轉時 pgrep 一直有結果，改看 asr_transcribe.sh 的鎖；
  # whisper-cli 本身另有 lockf 排隊。
  local L="${TMPDIR:-/tmp}/asr_transcribe.lock" o
  while o=$(cat "$L" 2>/dev/null) && [ -n "$o" ] && kill -0 "$o" 2>/dev/null; do
    sleep 5
  done
}

FAILED=""
# 欄位：輸出目錄｜提示詞｜音檔（檔名，位於語音備忘錄目錄）
while IFS='|' read -r OUT PROMPT FILE; do
  [ -z "$OUT" ] && continue
  case "$FILE" in /*|1151/*) AUDIO="$FILE" ;; *) AUDIO="$VM/$FILE" ;; esac
  STEM="$(basename "$FILE" | sed -E 's/\.(m4a|wav)$//' | tr ' ' '_')"
  echo
  echo "######## $OUT  $STEM"
  [ -f "$AUDIO" ] || { echo "找不到音檔：$AUDIO"; FAILED="$FAILED $OUT/$STEM(無音檔)"; continue; }
  mkdir -p "$OUT"
  if [ ! -s "$OUT/$STEM.srt" ]; then
    wait_idle
    "$T/asr_transcribe.sh" --in "$AUDIO" --out-prefix "$OUT/$STEM" \
      --prompt-file "$PROMPT" --max-context 224 < /dev/null \
      || { FAILED="$FAILED $OUT/$STEM(轉錄)"; continue; }
  fi
  KARGS=()
  case "$OUT" in 1151/seminar/*) KARGS=(--known "$KNOWN") ;; esac
  "$T/asr_week.sh" --out-dir "$OUT" --terms "$TERMS" --prompt "$PROMPT" ${KARGS[@]+"${KARGS[@]}"} \
    --files "$AUDIO" < /dev/null || FAILED="$FAILED $OUT/$STEM(校正或檢查)"
done <<'EOF'
1151/seminar/asr/W13_1207|1151/seminar/asr/prompt-W13.txt|1151/seminar/asr/W13_1207/.cache/20261207_101603_TX01.wav
1151/constitution/asr/W13_1207|1151/constitution/asr/prompt-W13.txt|20261207 151202.m4a
EOF

echo
if [ -n "$FAILED" ]; then
  echo "未通過：$FAILED"
  exit 1
fi
echo "全部通過。"

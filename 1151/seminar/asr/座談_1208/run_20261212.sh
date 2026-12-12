#!/bin/bash
# 活動：〈憲法結構與憲政爭議：《釋憲學思心路》（二版）新書發表座談會〉，講者湯德宗前大法官，2026-12-08（二）19:00–21:00，
# 國立臺灣大學法律學院霖澤館 1403；流程 19:00–20:30 分享、20:30–21:00 提問。來源：phenom-publicity-studio
# campaigns/2026-12-08-ntu-law-tang-book-talk/campaign.json 與 sources/fact-check.md。提示詞不放講者姓名（speech-to-text 已知錯誤第 7 條）。
# 12/08 晚間座談會（18:55–21:40，憲法結構與憲政爭議），DJI TX02 六段以 dji_s24_concat.py 接成 audio/20261208_185528_TX02.wav（9,895 秒）。
# 音檔不得放 .cache/：asr_transcribe.sh 視 .cache/<前綴>.wav 為中間檔，轉完即刪。
cd "$(dirname "$0")" || exit 1
"/Users/iw/Documents/NTU/1141/whisper/whisper-rt-full/whisper-realtime/tools/asr_transcribe.sh" --in audio/20261208_185528_TX02.wav --out-prefix 20261208_185528_TX02 --prompt-file prompt.txt --max-context 224 < /dev/null

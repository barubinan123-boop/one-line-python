entry = "x=[3,1,4,1,5,9,2,6,5,3,5];print(''.join('\u2581\u2582\u2583\u2584\u2585\u2586\u2587\u2588'[int((v-min(x))/(max(x)-min(x) or 1)*7)] for v in x))"
import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)

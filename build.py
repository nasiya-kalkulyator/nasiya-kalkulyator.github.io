"""Makes ru/index.html from index.html. Run after every change to index.html:  python3 build.py"""
import re, json, subprocess, pathlib
root = pathlib.Path(__file__).parent
h = (root/"index.html").read_text()
src = h[h.index("const T={"):h.index("const SAMPLE")]
T = json.loads(subprocess.check_output(["node", "-e", src + ";console.log(JSON.stringify(T.ru))"]))
U = "https://nasiya-kalkulyator.github.io/"
title = "Калькулятор рассрочки в сумах — посчитать переплату | Узбекистан"
desc = "Бесплатный калькулятор рассрочки (насия) для Узбекистана: введите цену, первый взнос, срок и платёж в месяц — увидите переплату в сумах."
def one(p, r, s):
    s, n = re.subn(p, lambda m: r, s, count=1); assert n == 1, p; return s
h = one(r'<html lang="uz">', '<html lang="ru">', h)
h = one(r'<title>.*?</title>', f'<title>{title}</title>', h)
h = one(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', h)
h = one(r'<link rel="canonical" href=".*?">', f'<link rel="canonical" href="{U}ru/">', h)
h = one(r'<meta property="og:url" content=".*?">', f'<meta property="og:url" content="{U}ru/">', h)
h = one(r'<meta property="og:title" content=".*?">', '<meta property="og:title" content="Калькулятор рассрочки — настоящая цена">', h)
h = one(r'<meta property="og:description" content=".*?">', '<meta property="og:description" content="Узнайте, сколько вы переплатите, в сумах.">', h)
h = re.sub(r'(data-t="(\w+)"[^>]*>)[^<]*', lambda m: m[1] + T[m[2]], h)
(root/"ru").mkdir(exist_ok=True)
(root/"ru"/"index.html").write_text(h)

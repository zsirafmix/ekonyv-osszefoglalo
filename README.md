# E-könyv összefoglaló

Egyetlen HTML-fájlból álló böngészős alkalmazás: PDF / EPUB / TXT feltöltés, fejezetfelismerés, fejezetenkénti AI-összefoglaló és spoiler-elemzés („Ki a gyilkos? / Fordulat”).

Élő oldal: https://zsirafmix.github.io/ekonyv-osszefoglalo/

AI módok: API kulcsos (OpenAI, Groq, OpenRouter, Gemini, Mistral, Cerebras, Hugging Face, LM Studio, Ollama), Chrome beépített AI, Transformers.js, WebLLM, Pollinations (kulcs nélkül), Puter.js, KeylessAI.

Minden feldolgozás a böngészőben történik; a szöveg csak a kiválasztott AI-szolgáltatóhoz kerül.

## Fejlesztés / build

A `src.html` a forrás, az `index.html` és az `ekonyv-osszefoglalo.html` a buildelt, képeket beágyazó változat. Build a repo gyökeréből:

```
python3 build.py
```

Kulcs nélküli alapértelmezett mód (Pollinations): a `gen.pollinations.ai/v1` végpontot használja, ha az elutasítja a kulcs nélküli hívást, automatikusan a klasszikus `text.pollinations.ai` végpontra vált (45 mp-es ütem, napi 100 válasz IP-címenként). A régi KeylessAI proxy (`keylessai.thryx.workers.dev`) már nem elérhető, ezért az a mód is a `gen.pollinations.ai`-ra mutat. Tartós, megbízható használathoz ingyenes API-kulcs ajánlott (pl. Groq, Gemini, OpenRouter `:free` modellek).

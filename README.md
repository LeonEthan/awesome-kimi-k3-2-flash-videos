# Awesome Kimi K3.2 Flash Videos

Excellent **3D videos** people made with **[Kimi K3.2 Flash](https://www.kimi.ai/blog/kimi-k3-2-flash)**, collected from across the web, especially X and GitHub, each with a prompt: the creator's published one where it exists, otherwise one inferred from the video frames and labeled 反推 prompt.

This repo is modeled on the structure of [awesome-opus5-6-videos](https://github.com/KinGao294/awesome-opus5-6-videos), but focuses on Kimi K3.2 Flash 3D cases only. No third-party promo content.

- **7 video cases** in [data/videos.json](data/videos.json) (sorted by views): 1 with the creator's published prompt, 6 with a prompt inferred from the video frames
- **7** prompt files in [prompts/](prompts/): **1** published by the creators (**0** of them marked as partial prompts) and **6** inferred
- Every inferred prompt is labeled **反推 prompt** (inferred from the video frames). It is not the creator's original text. In [data/videos.json](data/videos.json) these cases have `prompt_inferred: true`.
- Only cases whose post or creator explicitly attributes the work to Kimi K3.2 Flash are included. Pre-release demos attributed only to the Arena stealth model "kinglet" are left out.
- Metrics pulled from the X public API on **2026-12-22** (Beijing time)
- The video files are stored in this repo under [`assets/videos/`](assets/videos/) as MP4 (H.264). Each video is linked from the sections below.

## Top cases

| # | Author | Case | Views | Posted (北京时间) | Prompt | Preview | Video |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| 1 | [@songjun](https://x.com/songjun) | [The model I was testing was Kimi-K3.2 Flash, Moonshot's first Flash model. Below is a Three.js test video comparing it against Astra and Ter](https://x.com/songjun/status/2135197804910063897) | 3,423 | 2026-12-22 10:16 | [反推 prompt](prompts/songjun-063897.md) | [preview](https://pbs.twimg.com/amplify_video_thumb/2135197694612406272/img/IvEJdL21SCjgQRVQ.jpg) | [video 1](assets/videos/01-songjun-063897.mp4) · [video 2](assets/videos/01-songjun-063897-2.mp4) |
| 2 | [@songjun](https://x.com/songjun) | [Kimi-K3.2-Flash compared to Astra and Terra. Three.js test of a boxing match. This is Flash model, not Pro. More test videos coming. Also, t](https://x.com/songjun/status/2135198678927454331) | 3,098 | 2026-12-22 10:20 | [反推 prompt](prompts/songjun-454331.md) | [preview](https://pbs.twimg.com/amplify_video_thumb/2135198589634945024/img/8rl9QL9sPJZQJ6D4.jpg) | [video 1](assets/videos/02-songjun-454331.mp4) · [video 2](assets/videos/02-songjun-454331-2.mp4) |
| 3 | [@songjun](https://x.com/songjun) | [Kimi-K3.2-Flash vs Astra/Terra Build a GTA6 web game. honestly great performance for its size. https://t.co/gOCc51mfIt https://t.co/io8u21h8](https://x.com/songjun/status/2135199654379978905) | 1,348 | 2026-12-22 10:24 | [反推 prompt](prompts/songjun-978905.md) | [preview](https://pbs.twimg.com/amplify_video_thumb/2135199559207047168/img/KT4e5UazbSMeMWd9.jpg) | [video 1](assets/videos/03-songjun-978905.mp4) · [video 2](assets/videos/03-songjun-978905-2.mp4) |
| 4 | [@bei351009016](https://x.com/bei351009016) | [解禁了终于可以说了😃，我爱Kimi， 有幸参与了这次Kimi K3.2 flash的内部测试，体验非常棒👍。 这个模型在3D建模方面的能力让我惊喜， 这个鹈鹕模型就是他使用Blender自己建模出来的， 作为一个flash模型它非常的强大。 提示词我会放在评论区。 https:/](https://x.com/bei351009016/status/2135206813180268700) | 474 | 2026-12-22 10:52 | [Prompt](prompts/bei351009016-268700.md) | [preview](https://pbs.twimg.com/amplify_video_thumb/2135206726421102592/img/E4hPvHt6gxW8hO1u.jpg) | [video](assets/videos/04-bei351009016-268700.mp4) |
| 5 | [@Kmno4Z62942](https://x.com/Kmno4Z62942) | [Kimi K3.2 Flash 这个模型真的太棒了！我感觉比 3.1 Pro 还要好。用它做了三个案例：3A 级 FPS、日式街道和《轻音少女》K-ON! 场景建模。这个模型的速度真的很快，大概有两三百 tokens/秒！ 最喜欢的是《轻音少女》K-ON 的场景建模：把轻音部的茶](https://x.com/Kmno4Z62942/status/2135198160289198099) | 349 | 2026-12-22 10:18 | [反推 prompt](prompts/Kmno4Z62942-198099.md) | [preview](https://pbs.twimg.com/amplify_video_thumb/2135196812109885440/img/T-tWcd6y-gI-XCZ8.jpg) | [video 1](assets/videos/05-Kmno4Z62942-198099.mp4) · [video 2](assets/videos/05-Kmno4Z62942-198099-2.mp4) · [video 3](assets/videos/05-Kmno4Z62942-198099-3.mp4) |
| 6 | [@KilianW146391](https://x.com/KilianW146391) | [Game of Thrones Opening Title Sequence generated in one-shot by Kimi K3.2 Flash. Everything made in three.js with no external assets at all.](https://x.com/KilianW146391/status/2135209505143378213) | 105 | 2026-12-22 11:03 | [反推 prompt](prompts/KilianW146391-378213.md) | [preview](https://pbs.twimg.com/amplify_video_thumb/2135206424955531264/img/9ju_mdh0Q9Kc4bZL.jpg) | [video](assets/videos/06-KilianW146391-378213.mp4) |
| 7 | [@hungryturbo](https://x.com/hungryturbo) | [用刚上线的 Kimi K3.2 Flash 跑了个 3D 鹈鹕骑自行车，出来的画面真给我看呆了。 Kimi 其实一直是我心里，审美断档第一的模型。 真想不到，如今，一个轻量 Flash 模型也能有这种顶级审美了。 不多说了，大家直接看细节，这波你们给打几分？](https://x.com/hungryturbo/status/2135207936641409085) | 46 | 2026-12-22 10:56 | [反推 prompt](prompts/hungryturbo-409085.md) | [preview](https://pbs.twimg.com/amplify_video_thumb/2135207658391314432/img/9QrxNvHmO1mnuLEM.jpg) | [video](assets/videos/07-hungryturbo-409085.mp4) |

## More cases

| # | Author | Case | Views | Prompt | Video |
| --- | --- | --- | ---: | --- | --- |

## Videos

Each video below is stored in this repo. Click a preview or a file link to open the MP4.

### 1. @songjun

[Original post](https://x.com/songjun/status/2135197804910063897) · [反推 prompt](prompts/songjun-063897.md)

[![Video 1 preview](assets/videos/01-songjun-063897.jpg)](assets/videos/01-songjun-063897.mp4)

[Video 1 file: assets/videos/01-songjun-063897.mp4](assets/videos/01-songjun-063897.mp4)

[![Video 2 preview](assets/videos/01-songjun-063897-2.jpg)](assets/videos/01-songjun-063897-2.mp4)

[Video 2 file: assets/videos/01-songjun-063897-2.mp4](assets/videos/01-songjun-063897-2.mp4)

### 2. @songjun

[Original post](https://x.com/songjun/status/2135198678927454331) · [反推 prompt](prompts/songjun-454331.md)

[![Video 1 preview](assets/videos/02-songjun-454331.jpg)](assets/videos/02-songjun-454331.mp4)

[Video 1 file: assets/videos/02-songjun-454331.mp4](assets/videos/02-songjun-454331.mp4)

[![Video 2 preview](assets/videos/02-songjun-454331-2.jpg)](assets/videos/02-songjun-454331-2.mp4)

[Video 2 file: assets/videos/02-songjun-454331-2.mp4](assets/videos/02-songjun-454331-2.mp4)

### 3. @songjun

[Original post](https://x.com/songjun/status/2135199654379978905) · [反推 prompt](prompts/songjun-978905.md)

[![Video 1 preview](assets/videos/03-songjun-978905.jpg)](assets/videos/03-songjun-978905.mp4)

[Video 1 file: assets/videos/03-songjun-978905.mp4](assets/videos/03-songjun-978905.mp4)

[![Video 2 preview](assets/videos/03-songjun-978905-2.jpg)](assets/videos/03-songjun-978905-2.mp4)

[Video 2 file: assets/videos/03-songjun-978905-2.mp4](assets/videos/03-songjun-978905-2.mp4)

### 4. @bei351009016

[Original post](https://x.com/bei351009016/status/2135206813180268700) · [Prompt](prompts/bei351009016-268700.md)

[![Video preview](assets/videos/04-bei351009016-268700.jpg)](assets/videos/04-bei351009016-268700.mp4)

[Video file: assets/videos/04-bei351009016-268700.mp4](assets/videos/04-bei351009016-268700.mp4)

### 5. @Kmno4Z62942

[Original post](https://x.com/Kmno4Z62942/status/2135198160289198099) · [反推 prompt](prompts/Kmno4Z62942-198099.md)

[![Video 1 preview](assets/videos/05-Kmno4Z62942-198099.jpg)](assets/videos/05-Kmno4Z62942-198099.mp4)

[Video 1 file: assets/videos/05-Kmno4Z62942-198099.mp4](assets/videos/05-Kmno4Z62942-198099.mp4)

[![Video 2 preview](assets/videos/05-Kmno4Z62942-198099-2.jpg)](assets/videos/05-Kmno4Z62942-198099-2.mp4)

[Video 2 file: assets/videos/05-Kmno4Z62942-198099-2.mp4](assets/videos/05-Kmno4Z62942-198099-2.mp4)

[![Video 3 preview](assets/videos/05-Kmno4Z62942-198099-3.jpg)](assets/videos/05-Kmno4Z62942-198099-3.mp4)

[Video 3 file: assets/videos/05-Kmno4Z62942-198099-3.mp4](assets/videos/05-Kmno4Z62942-198099-3.mp4)

### 6. @KilianW146391

[Original post](https://x.com/KilianW146391/status/2135209505143378213) · [反推 prompt](prompts/KilianW146391-378213.md)

[![Video preview](assets/videos/06-KilianW146391-378213.jpg)](assets/videos/06-KilianW146391-378213.mp4)

[Video file: assets/videos/06-KilianW146391-378213.mp4](assets/videos/06-KilianW146391-378213.mp4)

### 7. @hungryturbo

[Original post](https://x.com/hungryturbo/status/2135207936641409085) · [反推 prompt](prompts/hungryturbo-409085.md)

[![Video preview](assets/videos/07-hungryturbo-409085.jpg)](assets/videos/07-hungryturbo-409085.mp4)

[Video file: assets/videos/07-hungryturbo-409085.mp4](assets/videos/07-hungryturbo-409085.mp4)

## Cases with reverse-engineered prompts (反推 prompt)

The creators of these 6 cases did not publish their prompts. Each prompt linked here was inferred from the video frames and is labeled 反推 prompt; it is not the creator's original text. The videos are stored in [`assets/videos/`](assets/videos/) and shown below.

### 1. [@songjun](https://x.com/songjun/status/2135197804910063897)

The model I was testing was Kimi-K3.2 Flash, Moonshot's first Flash model. Below is a Thr…

提示词：[反推 prompt](prompts/songjun-063897.md)

[![Video 1 preview](assets/videos/01-songjun-063897.jpg)](assets/videos/01-songjun-063897.mp4)

[![Video 2 preview](assets/videos/01-songjun-063897-2.jpg)](assets/videos/01-songjun-063897-2.mp4)

### 2. [@songjun](https://x.com/songjun/status/2135198678927454331)

Kimi-K3.2-Flash compared to Astra and Terra. Three.js test of a boxing match. This is Fla…

提示词：[反推 prompt](prompts/songjun-454331.md)

[![Video 1 preview](assets/videos/02-songjun-454331.jpg)](assets/videos/02-songjun-454331.mp4)

[![Video 2 preview](assets/videos/02-songjun-454331-2.jpg)](assets/videos/02-songjun-454331-2.mp4)

### 3. [@songjun](https://x.com/songjun/status/2135199654379978905)

Kimi-K3.2-Flash vs Astra/Terra Build a GTA6 web game. honestly great performance for its…

提示词：[反推 prompt](prompts/songjun-978905.md)

[![Video 1 preview](assets/videos/03-songjun-978905.jpg)](assets/videos/03-songjun-978905.mp4)

[![Video 2 preview](assets/videos/03-songjun-978905-2.jpg)](assets/videos/03-songjun-978905-2.mp4)

### 4. [@Kmno4Z62942](https://x.com/Kmno4Z62942/status/2135198160289198099)

Kimi K3.2 Flash 这个模型真的太棒了！我感觉比 3.1 Pro 还要好。用它做了三个案例：3A 级 FPS、日式街道和《轻音少女》K-ON! 场景建模。这个模型的速…

提示词：[反推 prompt](prompts/Kmno4Z62942-198099.md)

[![Video 1 preview](assets/videos/05-Kmno4Z62942-198099.jpg)](assets/videos/05-Kmno4Z62942-198099.mp4)

[![Video 2 preview](assets/videos/05-Kmno4Z62942-198099-2.jpg)](assets/videos/05-Kmno4Z62942-198099-2.mp4)

[![Video 3 preview](assets/videos/05-Kmno4Z62942-198099-3.jpg)](assets/videos/05-Kmno4Z62942-198099-3.mp4)

### 5. [@KilianW146391](https://x.com/KilianW146391/status/2135209505143378213)

Game of Thrones Opening Title Sequence generated in one-shot by Kimi K3.2 Flash. Everythi…

提示词：[反推 prompt](prompts/KilianW146391-378213.md)

[![Video preview](assets/videos/06-KilianW146391-378213.jpg)](assets/videos/06-KilianW146391-378213.mp4)

### 6. [@hungryturbo](https://x.com/hungryturbo/status/2135207936641409085)

用刚上线的 Kimi K3.2 Flash 跑了个 3D 鹈鹕骑自行车，出来的画面真给我看呆了。 Kimi 其实一直是我心里，审美断档第一的模型。 真想不到，如今，一个轻量 Fl…

提示词：[反推 prompt](prompts/hungryturbo-409085.md)

[![Video preview](assets/videos/07-hungryturbo-409085.jpg)](assets/videos/07-hungryturbo-409085.mp4)

## How prompts are handled

1. Prefer the prompt text the creator published in the post, a reply, a long note, or a linked thread.
2. Reproduce it verbatim and link the source.
3. When the creator did not publish the prompt, infer one from the video frames and label it 反推 prompt, so it is never presented as the creator's original text.

## Contribute

Open a PR with:

- original post URL
- one-line description
- the published prompt + source link, or an inferred prompt labeled 反推 prompt

## License

MIT. Original videos and prompts remain with their creators.

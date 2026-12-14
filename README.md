<h1 align="center">雨夜港口的巨型机甲</h1>

<p align="center"><strong>BREAKER DELTA　/　破浪者德尔塔　·　34 号机</strong></p>
<p align="center">Blender 5.2.5 LTS　·　Cycles + OptiX　·　AutoDL vGPU-48GB × 1 卡</p>

[![雨幕下的 34 号机，海面低机位仰拍。左侧货轮和岸桥、三架救援机与前景浪头共同交代机甲尺度。点击查看原始 PNG。](docs/gallery/hero.jpg)](交付/stills/01_hero.png)

<p align="center"><strong>30 秒有声短片　 ·　1920 × 1080　 ·　24 fps　 ·　14 个镜头　 ·　720 帧</strong></p>

<p align="center">
  <a href="https://github.com/hanbaohajimi/gpt_astra6.3_blender/releases/download/v1.0.0/Breaker_Delta_34_1080p.mp4"><strong>下载 1080p 成片</strong></a>　 ·　
  <a href="https://github.com/hanbaohajimi/gpt_astra6.3_blender/releases/download/v1.0.0/Breaker_Delta_34.blend"><strong>打开 Blender 工程</strong></a>　 ·　
  <a href="docs/SHOTS.md"><strong>逐镜看原图</strong></a>　 ·　
  <a href="https://github.com/hanbaohajimi/gpt_astra6.3_blender/releases/tag/v1.0.0"><strong>完整离线包</strong></a>
</p>

一台将近 70 米高的机甲站在防波堤外。镜头贴着浪尖靠近，绕过后腰，沿脊柱升到双翼之间。一架救援直升机从镜头前掠过，探照灯把视线送回机甲的面罩。

这支短片从 Blender 空场景开始制作。项目作者负责改编题面、选择参考图和逐轮审片，Codex 用 Python 搭建模型、材质、港区、镜头与声音。这里保留了从 **07 号初稿** 到 **34 号双拳版** 的修改过程。页面中的动画来自项目实渲画面，点击静帧可以放大看细节。

## 从初稿的 70 分开始

第一版做完，审片时得到的评价是「顶多 70 分」。接下来的要求很明确，解除五小时限制，优先保证效果。95 分是这次精修的目标，下面把同一部位的两版画面放在一起，留给观看者判断。

| 07 号初稿 · 海面仰拍 | 34 号终稿 · 同一帧位 |
|:---:|:---:|
| [![初稿，双腿和手肘较为对称](docs/gallery/v1-029.jpg)](docs/gallery/v1-029.jpg) | [![终稿，左脚前压，双手握拳](docs/gallery/f029.jpg)](交付/stills/01_hero.png) |

原方案是稳立守港。第一轮把一只手收成拳，后来又收到一句「能否改成双手握拳」。最后保留了两只握紧的手，左右腕角度各异。左脚前踏，右脚后撑，肩线和髋线朝相反方向转。**脚底仍在海面下 12 米，脚底到头盔顶实测 69.05 米。**

<p align="center">
  <img src="docs/gallery/turn.gif" width="760" alt="34 号机同步转台，左侧是灰模，右侧是上漆后的机体。转过侧面与背面可看见错步、翼根、膝窝和足跟。">
</p>
<p align="center"><sub>同一套几何体的两种观察方式。左侧看体块与关节，右侧看漆面、编号与分缝。</sub></p>

| 右拳 · 第 327 帧 | 左拳 · 第 431 帧 |
|:---:|:---:|
| [![右拳的指背、拇指和腕环](docs/gallery/f327.jpg)](docs/frames/F327.png) | [![左拳和腕部的外侧结构](docs/gallery/f431.jpg)](docs/frames/F431.png) |

## 三张截图引出的重做

第二轮审片单独截出了头盔、胸炉和腰髋。放大后，面罩贴在脸上，旋叶和光源挤在同一层，髋部的杆件也看不清支撑在哪里。于是把这三处拆开，分别从正面、斜侧和运动镜头里复查。

| 07 号初稿 | 34 号终稿 · 点击查看 1080p 原图 |
|:---:|:---:|
| ![旧头盔，面窗与颊甲](docs/gallery/v1-132.jpg) | [![新头盔，中央眉梁、深窗框与颊侧通风叶片](docs/gallery/f132.jpg)](docs/frames/F132.png) |
| ![旧炉口，薄叶片紧贴亮面](docs/gallery/v1-230.jpg) | [![新炉口，铜质内唇、叶根和凹进的炉壁](docs/gallery/f230.jpg)](docs/frames/F230.png) |
| ![旧腰髋，中央甲与两侧连杆](docs/gallery/v1-291.jpg) | [![新腰髋，叠甲、轴座和活塞连接](docs/gallery/f291.jpg)](docs/frames/F291.png) |

- **头盔**　让金色面窗退到眉梁后面，颊侧开出通风槽。镜头横移时，窗框和叶片会在玻璃上投下不同的阴影。
- **胸炉**　十五片有扭转角的曲面叶片围绕轴毂转动。外圈、铜色内唇和炉壁前后错开，斜看时能看到叶背。
- **腰髋**　腹甲分层收进腰圈。Y 形护板下面露出转座和活塞接头，留出能看穿的活动间隙。

| 炉口 · 旋叶与暖光 | 小腿 · 浪花冲高和回落 |
|:---:|:---:|
| ![胸炉旋叶循环动画](docs/gallery/furnace.gif) | ![海浪撞击腿甲的循环动画](docs/gallery/wave.gif) |

## 让雨水经过一层旧漆

[![左肩 34 跨缝喷号、边缘裸钢、面罩、护领与水线](docs/gallery/f198.jpg)](交付/stills/02_detail.png)

审片时发现机身数字与选定的参考照片不一致，最终决定统一用 **34**。喷号跨过装甲板缝，油漆磨穿的部位露出底层金属。迎雨面、经常摩擦的边角和凹槽底部各自有不同的粗糙度，锈痕顺着水流往下走。换完站姿后，还要重新计算水滴贴在甲片上的位置。

| 第 554 帧 · 腰背上移 | 第 598 帧 · 绕到双翼后方 |
|:---:|:---:|
| [![后髋上的 34 和逐节机械脊柱](docs/gallery/f554.jpg)](docs/frames/F554.png) | [![翼板翻边、散热百叶与脊柱](docs/gallery/f598.jpg)](交付/stills/03_reverse.png) |

## 把镜头转向港口

「远处的房屋很粗糙啊」让修改范围从机甲一直延伸到远岸。近处的建筑有凹进墙面的窗井、阳台和玻璃后的遮挡。远处的建筑靠楼层高度、屋顶设备和亮窗分布拉开距离。下面两张来自检查机位，便于观察建筑本身。

| 初稿 · 简单发光窗 | 精修 · 窗框、阳台与室内遮挡 |
|:---:|:---:|
| ![早期楼房的发光窗格](docs/gallery/v1-houses.jpg) | [![精修后楼房外墙与窗边内部结构](docs/gallery/v2-houses.jpg)](docs/gallery/v2-houses.jpg) |

[![高空看货轮、岸桥、堆场和近海中的机甲](docs/gallery/f075.jpg)](docs/frames/F075.png)

### 让直升机经得住近拍

最初，直升机只在全景里交代比例。连续两次反馈都指向它的真实感，于是专门留了 **第 627–671 帧** 给救援机飞越。重建弧面机舱、分层风挡、舱门、轮架和旋翼之后，正面检查又发现仪表台穿出玻璃，随后将它缩窄并退回座舱。

| 初稿 · 机舱外形 | 精修 · 机身与起落架 |
|:---:|:---:|
| ![初稿救援机](docs/gallery/v1-sar.jpg) | [![精修后救援机窗框、铆钉、轮架与机尾](docs/gallery/v2-sar.jpg)](docs/gallery/v2-sar.jpg) |

<p align="center"><a href="docs/frames/F627.png"><img src="docs/gallery/flyby.gif" width="800" alt="救援直升机从雨中掠过，镜头顺着探照灯转向机甲。点击查看首帧原图。"></a></p>

## 闭上眼睛也能听到距离

雨、风、海浪、港区、旋翼和炉腔声由 [sound.py](交付/source/sound.py) 合成。声音使用摄影机与飞行器逐帧位置计算距离和左右声像。短片没有对白或配乐，建议戴耳机听一次[独立混音](交付/mix.wav)。

| 时间 | 画面与声音 |
| --- | --- |
| 15.917 秒 · F383 | 白沫撞上小腿，低频冲击与水花同时到达峰值。 |
| 20.917 秒 · F503 | 闪电照亮云底、远岸和湿甲，先看见光。 |
| 21.875 秒 · F526 | 相隔 23 帧，约 0.96 秒后听到雷声。余响跟进背部镜头。 |

[![最终全景，前景海浪、中景双拳机甲与后景港区](docs/gallery/f720.jpg)](docs/frames/F720.png)

<sub>第 720 帧。肩甲上的 34 是机身编号，画面左侧的 07 是岸桥作业号，808 是货轮舷号。</sub>

## 制作环境与验收

| 项目 | 本次使用的设置 |
| --- | --- |
| 远程设备 | **AutoDL · vGPU-48GB × 1 卡**。单卡渲染，按帧分队列并行，最多三条队列共用同一张卡。 |
| 建模与渲染 | Blender 5.2.5 LTS、Python、Cycles、OptiX、AgX Medium High Contrast |
| 采样 | 自适应采样，最低 32、最高 192，开启降噪 |
| 画面 | 1920 × 1080 全尺寸渲染，24 fps，H.264 High，BT.709 |
| 声音 | 独立 WAV 为 48 kHz、24 位双声道 PCM，成片使用 AAC 立体声 |

对 720 张原始 PNG 和整条视频进行了逐帧检查，确认没有缺帧、重复画面或插帧。14 个镜头的第一帧都是编码关键帧。对齐色彩范围后，压缩前后画面的平均 SSIM 为 0.98925。这项数值衡量编码保真度，造型和质感请看上面的对照图。

**制作边界**　机甲保持迎浪戒备的站姿。海浪、白沫、贴甲水流和飞溅采用程序化几何、材质和关键帧。远景房间只做到窗边，驾驶员是座舱内的比例人偶。镜头中的旋翼和快速摇移保留了运动模糊。

## 打开工程，逐步看它怎么做出来

- [**下载正式工程**](https://github.com/hanbaohajimi/gpt_astra6.3_blender/releases/download/v1.0.0/Breaker_Delta_34.blend) 后打开 `FILM` 场景，按小键盘 **0** 切换相机，按 **F12** 渲染当前帧。切到 `INSPECT` 看三视图，切到 `WIRE` 看右肘网格。
- [**下载精修过程工程**](https://github.com/hanbaohajimi/gpt_astra6.3_blender/releases/download/v1.0.0/Breaker_Delta_34_Process.blend) 后，在时间轴比较第 241 和 261 帧的右手、第 541 和 561 帧的座舱。这份工程使用独立的分步时间轴。
- [**下载完整离线包**](https://github.com/hanbaohajimi/gpt_astra6.3_blender/releases/download/v1.0.0/Breaker_Delta_34_Studio.zip) 后解压，双击 `开始浏览.html`。可以逐帧看成片、拖动对照线、旋转机体，也能打开初稿的 18 个 Blender 快照。
- [**阅读建模手记**](docs/PROCESS.md) · [**浏览 14 镜头画廊**](docs/SHOTS.md) · [**查看复渲说明**](交付/README.md) · [**从空场景重建**](交付/source/说明.md)

仓库用 Git LFS 保存主工程和成片。安装 Git LFS 后可连同源码一起克隆。

```bash
git lfs install
git clone https://github.com/hanbaohajimi/gpt_astra6.3_blender.git
cd gpt_astra6.3_blender
git lfs pull
```

## 题目来源

项目由本地改编的 Blender 创作题发展而来，原题出自 Wendystar 的 [AI-All-Round-Bench · 雨夜港口的巨型机甲](https://github.com/Wendystar0628/AI-All-Round-Bench/blob/main/topics/审美全能/题面/硬表面建模/雨夜港口的巨型机甲.md)。本次按项目作者的后续要求取消五小时时限，使用远程并行渲染，并采用 34 号与双拳站姿。参考照片只用于造型观察，仓库展示的是本项目的建模与渲染成果。

# Triomi 番剧规则

Triomi 播放源目录。通过 Kazumi 兼容格式同步上游的现役规则和已归档规则，并发布单独维护的播放来源。

- 仓库地址：`https://raw.githubusercontent.com/HyperionHXH/triomi-anime-rules/main/catalog/index.json`
- [现役索引](catalog/index.json) · [归档索引](catalog/archive.json) · [上游提交](catalog/upstream.json)
- 在 Triomi 打开「追番 → 设置 → 番剧规则与来源 → 添加插件来源」。归档规则须单独确认安装，默认停用。

## 同步与自有来源

GitHub Actions 每 15 分钟检查一次上游，实际执行时间取决于 GitHub 调度。可手动运行 **Sync KazumiRules**。生成器从同一上游提交读取索引和规则，保留文件原始内容以及 `deprecated` 状态。若校验失败，已发布目录保持可用。

把自有 Kazumi JSON 放到 `custom/`，文件名须与规则 `name` 相同，避免与上游同名。修改规则时递增 `version`。推送到 `main` 后自动重建目录。`catalog/` 是生成产物。

- `triomi-blender-open-movies` 检索 Blender 官方 PeerTube 开放电影频道，例如 *HERO*。频道也发布幕后内容，具体作品和署名信息见 [Blender Studio](https://studio.blender.org/films/) 与 [官方频道](https://video.blender.org/c/blender_open_movies/videos)。
- `triomi-morevna-animation` 检索 Morevna Project 的开放动画频道。可用 `Pepper` 搜索《Pepper & Carrot》。[工作室](https://morevnaproject.org/) · [播放频道](https://peertube.touhoppai.moe/c/9e950da8-5f2f-481c-b81c-185734bf62eb/videos)
- `triomi-commons-classic-anime` 检索 [Wikimedia Commons](https://commons.wikimedia.org/wiki/Category:Anime_videos) 中标记为日本公版的经典动画。可用 `Monkey King`、`Kobu-tori` 搜索；这两部已在 Android 和 Windows 验证起播。影片版权状态和署名以各文件页面为准。搜索服务偶尔繁忙，不适合查找当季番剧。
- `triomi-bloodspell` 只检索 Strange Company 通过 Internet Archive 发布的 [BloodSpell](https://archive.org/details/BloodSpell_Episode_1) 独立动画剧集；授权及署名见各集页面。可用 `Episode 4` 搜索。已用 Android 模拟器和 Windows 验证本集可起播；Windows 验收使用现有网络代理，直连媒体超时。
- `triomi-nina-paley` 仅收录 Nina Paley 官方发布的两部动画长片：[Sita Sings the Blues](https://www.sitasingstheblues.com/watch.html)（搜 `Blues`）和 [Seder Masochism](https://sedermasochism.com/download/)（搜 `Seder`）。两部均在 Android 模拟器和 Windows 验证起播；Windows 验收使用现有网络代理。[Sita 的配乐条款](https://www.sitasingstheblues.com/license.html#restrictions)另有约束。
- `triomi-fedi-classic-cartoons` 检索 [Fedi.Video 的动画频道](https://fedi.video/c/animation)中标注公版的作品。`Skeleton Dance`、`Mechanical Monsters`、`Steamboat Willie` 已在 Android 模拟器和 Windows 验证起播；公版状态以所在地法律为准。
- `triomi-pencilmation` 收录 Ross Bollinger 在 Internet Archive 发布的 11 部早期《Pencilmation》短片，授权为 [CC BY-NC 2.5](https://creativecommons.org/licenses/by-nc/2.5/)。`First Episode`、`Turtles in Time` 已在 Android 模拟器和 Windows 验证起播。
- `triomi-traniello-animation` 收录 Raffaella Traniello 发布的 6 部动画短片，署名和 CC 授权见各作品页面。[`Pasta`](https://archive.org/details/PastaAnimation)、[`Cristallino`](https://archive.org/details/Cristallino_201503) 已在 Android 模拟器和 Windows 验证起播。
- `triomi-delaware-stop-motion` 收录 Delaware Based Productions 的 4 部 Ermo 定格动画短片，授权为 [CC BY-NC-SA 2.0](https://creativecommons.org/licenses/by-nc-sa/2.0/)。搜 `Ermo`；[Ermo Jr.](https://archive.org/details/ermo_jr) 与 [The Ermo Show](https://archive.org/details/the_ermo_show) 已在 Android 模拟器和 Windows 验证起播。
- `triomi-holistic-forge-animation` 收录 [Holistic Forge Works 工作室](https://www.holisticforgeworks.com/art/)公开的 `CaptainFlamedog` 与 `E133_10` 两部实验短片，授权为 [CC BY-NC 2.5](https://creativecommons.org/licenses/by-nc/2.5/)。搜 `Holistic Forge`；两部均在 Android 模拟器和 Windows 验证起播。
- `triomi-kapsenberg-raaijmakers` 收录 Filmcollectief 发布的 5 部荷兰动画短片，授权为 [CC BY-ND 3.0](https://creativecommons.org/licenses/by-nd/3.0/)。[`Forbidden Fruit`](https://archive.org/details/animation-forbidden-fruit)、[`Flower Power`](https://archive.org/details/animation-flower-power) 已在 Android 模拟器和 Windows 验证起播。
- `triomi-nasa-lucy` 从 [NASA 官方视频库](https://images.nasa.gov/) 检索《Lucy’s Journey》航天科普动画，不提供当季番剧。搜 `Lucy`、`Launch` 或 `Instruments`；第 1、4 集已在 Android 模拟器和 Windows 验证起播。[NASA 媒体使用条款](https://www.nasa.gov/nasa-brand-center/images-and-media/)。
- `triomi-fsfe-ada` 检索 [FSFE 发布的《Ada & Zangemann》动画电影](https://fsfe.org/activities/ada-zangemann/movie.html)。搜 `Ada`；英语和德语版已在 Android 模拟器和 Windows 验证起播。
- `triomi-horscine-animation` 检索 [HorsCiné 动画目录](https://horscine.org/technique/animation/)，通过站方嵌入播放器获取视频。`Bendito`（第 II 部）和 `baron de crac` 已在 Android 模拟器和 Windows 验证起播；[作品授权说明](https://horscine.org/licences/)。
- `triomi-mccay-silent-animation` 收录 Winsor McCay 的四部早期无声动画。`Little Nemo` 和 `Gertie` 已在 Android 模拟器和 Windows 验证起播。[美国国会图书馆的早期动画资料](https://www.loc.gov/collections/origins-of-american-animation/about-this-collection/)。
- `triomi-prelinger-animation` 收录 [Prelinger 档案馆](https://archive.org/details/prelinger) 明确标记为公版的四部早期动画。`Junior Raindrop` 和 `Cinderella` 已在 Android 模拟器和 Windows 验证起播。[档案馆的授权说明](https://www.prelinger.com/prelarch.html)。
- `triomi-wellcome-animated-shorts` 检索 Wellcome Collection 的两部科普动画，均按馆方标注的 CC BY-NC 4.0 发布：[`Kate's party`](https://wellcomecollection.org/works/be6gwe5a)、[`The germ who came to dinner`](https://wellcomecollection.org/works/kf2sk7nv)。两部已在 Android 模拟器和 Windows 验证起播。
- `triomi-chomon-stop-motion` 收录 Segundo de Chomón 的四部早期定格与特技短片。[`Hotel`](https://archive.org/details/ElHotelElectrico) 和 [`Bob`](https://archive.org/details/LeThtrelectriqueDeBob) 已在两端验证起播。
- `triomi-private-snafu` 收录 [Private Snafu 历史动画](https://archive.org/details/private-snafu-collection)，包含时代偏见。搜 `Snafu`；`Spies` 和 `Malaria Mike` 已在两端验证起播。
- `triomi-starewicz-silent-animation` 收录 Ladislas Starewicz 的三部早期定格动画。`Revenge`、`Grasshopper`、`Leukanida` 三部已在两端验证起播；只列一个播放版本。
- `triomi-felix-silent` 收录四部早期《Felix the Cat》短片，部分版本带后配音乐。`Circus`、`Comicalamities` 已在两端验证起播。
- `triomi-alice-comedies` 收录两部早期《Alice Comedies》短片，`Wonderland` 和 `Stung` 均已在两端验证起播。
- `triomi-jibi` 检索 [叽哔动漫](https://www.jibi.cc/) 番剧目录。实测部分视频画面自带博彩广告，不是客户端弹幕。
- `triomi-haixingdmx` 检索 [海星动漫](https://www.haixingdmx.com/) 番剧目录。实测「播放列表 6」能起播，个别分片曾请求失败。
- `triomi-jiujiu` 检索 [久久动漫](https://www.jiujiudongman.com/) 的公开番剧目录。手动导入后用 `葬送的芙莉莲` 验证搜索、28 集目录和第 1 集起播，覆盖 Android 模拟器与 Windows。
- `triomi-xdm` 检索 [XDM 动漫](https://xdmdm.com/)；`triomi-dmbus` 是上游 `DM84` 同站的备用域名规则，不算独立新站。两条规则均用 `芙莉莲` 在 Android 模拟器与 Windows 验证搜索、分集和第 1 集起播。
- `triomi-ssrfun` 检索 [SSRFun](https://www.ssrfun.com/)；`triomi-hmgdm` 检索 [哈密瓜动漫](https://hmgdm.com/)。两站均以《葬送的芙莉莲》第 1 集完成 Android 模拟器与 Windows 起播验收。哈密瓜使用「线路一」；同集的「线路三」在 Windows 超时。
- `triomi-acfuns` 检索 [AcFuns](https://acfuns.net/)（不是 AcFun）。《黑塔利亚第四季》第 1 集已在 Android 模拟器和 Windows 验证起播。
- `triomi-windmill` 检索 [风车动漫(p)](https://www.fcdmcb.top/)。《葬送的芙莉莲》第 1 集以站内第二条线路在两端验证起播。
- `triomi-lunatics-animation` 检索 [Lunatics! 官方频道](https://tv.filmfreedom.net/c/lunatics_project)。`Textless Lunatics Pilot Opening`（CC BY-SA 4.0）已在两端验证起播；频道也包含制作花絮。
- `triomi-dora-video` 检索 [哆啦新番社](https://www.dora-video.cn/) 的哆啦 A 梦合集。搜 `新番`，第 897 集已在 Android 模拟器与 Windows 验证起播。
- `triomi-esa-paxi` 检索 [欧洲航天局的 Paxi 科普动画](https://www.esa.int/media-collection/paxi-animations)。搜 `Paxi`；`Paxi explores ice` 和 `Paxi explores exoplanets!` 已在 Android 模拟器与 Windows 验证起播。作品使用以 [ESA 媒体条款](https://www.esa.int/terms-and-conditions/terms-and-conditions-for-images-and-videos) 为准。

- `triomi-mifun`：从 [Animeko 社区订阅](https://github.com/creamycake-anime/animeko-subs) 发现 MiFun 的可用站点，按该站公开页面重新编写 Kazumi 规则。用《葬送的芙莉莲》第一季验证了搜索、28 集目录及「播放列表 1」第 1 集在 Android 模拟器和 Windows 起播。上游同站旧版 `mifun` 仍保留在归档。

自维护规则既有追番目录，也有经典动画档案、原创频道和科普动画。同站镜像和同站不同作品目录不算独立站点。

上游现役表示规则仍在 KazumiRules 目录。实际搜索和播放取决于站点、地区和播放器支持。
规则更新不需要重新安装 Triomi。在应用内刷新仓库查看新增规则；已安装来源可在「番剧规则与来源」检查更新。

上游规则保留 [KazumiRules 的 MIT 许可和版权声明](LICENSE)。媒体由各来源提供，作品授权以权利方说明为准。

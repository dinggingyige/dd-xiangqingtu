$ErrorActionPreference = 'Stop'
$proj = 'e1e6ec68-91b1-4cc1-82e3-cf5918856d3f'
$spaceViews = '2025efb0-1e1f-4a9e-88bd-53635b571b37'
$svcViews   = '9c3e9c03-146f-4539-8f18-f5a0f73b8460'

$BG = '统一背景：柔和奶油米黄色暖底（#FBF2DC到#F6E6C2极轻纵向渐变），铺满低透明度细密浅金棕底纹（四角小星星、小圆点、小云朵、细几何圆弧与虚线），图案大小均匀、密度适中、不花哨；四边与上下边缘底色完全一致，无纯色块。'
$STYLE = 'Q版二头身潮玩积木手办，圆润可爱，哑光塑胶质感，柔和棚拍柔光，浅投影，精致电商详情图。'

$prompt = "抖音电商详情竖版切片。顶部居中只有一处中等字号圆体标题「三步轻松拼装」，标题下方一行小字号副标题「可拆卸 · 可拼装 · 迷你积木手办」；标题和副标题全页只出现一次，禁止在左右两侧或其他位置重复标题。画面主体为横向三等分的三个圆角分镜卡片，从左到右：① 积木散件（白色头盔、蓝色鹿角、躯干、红色靴子等零件散落摆放）；② 拼装中（双手把鹿角、靴子等部件装到身体上）；③ 拼装完成后站立的小鹿手办，造型配色参考{{res:$spaceViews}}太空小鹿与{{res:$svcViews}}服务小鹿。三格之间用可爱小箭头连接，不要在卡片内重复大标题。$BG $STYLE"

$resp = dreamina-canvas node edit image --project-id $proj --node-id 'node_mj3mj8tbw8' --title '02-卖点-三步拼装' --mode i2i --model seedream_5.0_lite --ratio 3:4 --resolution 2K --count 1 --prompt $prompt --ref "res:$spaceViews" --ref "res:$svcViews" --resource-source "$spaceViews@$proj" --resource-source "$svcViews@$proj" --run --wait --timeout 10m --interval 5s --non-interactive --format json
$resp

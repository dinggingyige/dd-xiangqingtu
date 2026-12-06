$ErrorActionPreference = 'Stop'
$proj = 'e1e6ec68-91b1-4cc1-82e3-cf5918856d3f'
$spaceViews = '2025efb0-1e1f-4a9e-88bd-53635b571b37'
$svcViews   = '9c3e9c03-146f-4539-8f18-f5a0f73b8460'

$BG = '统一背景：柔和奶油米黄色暖底（#FBF2DC到#F6E6C2极轻纵向渐变），铺满低透明度细密浅金棕底纹（四角小星星、小圆点、小云朵、细几何圆弧与虚线），图案大小均匀、密度适中、不花哨；四边与上下边缘底色完全一致，无纯色块。'
$STYLE = 'Q版二头身潮玩积木手办，圆润可爱，哑光塑胶质感，柔和棚拍柔光，浅投影，精致电商详情图。'
$FONT = '字体层级：本页标题为中等字号圆润可爱圆体（约为首屏大标题的二分之一），副标题与正文为全篇统一小字号圆体。'

$nodes = @()

# 02 卖点：三步拼装
$p2 = "抖音电商详情竖版切片。画面为横向三格圆角分镜卡片，从左到右依次：① 散落的积木零件（白色头盔、蓝色鹿角、躯干、红色靴子等散件）；② 拼装中，双手把部件组合到身体上；③ 完成后站立的小鹿手办，造型配色还原参考图。三格之间用可爱小箭头连接。顶部中等字号圆体标题「三步轻松拼装」，下方小字号副标题「可拆卸 · 可拼装 · 迷你积木手办」。左侧{{res:$spaceViews}}为太空小鹿参考，右侧{{res:$svcViews}}为服务小鹿参考。$BG $FONT $STYLE"
$nodes += ,@('02-卖点-三步拼装', $p2)

# 03 正面
$p3 = "抖音电商详情竖版切片。两款手办正面视角并排站立：左侧{{res:$spaceViews}}太空小鹿正面——白色宇航头盔与白色连体服、蓝色螺旋雪花鹿角、橘粉腮红、红靴、胸前红色CRCC徽章，背后淡淡融入星空；右侧{{res:$svcViews}}服务小鹿正面——军绿色背带裤围裙、橙棕珊瑚状鹿角、米色面部、奶白CRCC底座，背后淡淡融入咖啡餐厅。顶部中等字号圆体标题「正面 · FRONT」，下方小字号分别标注「太空小鹿」「服务小鹿」。$BG $FONT $STYLE"
$nodes += ,@('03-三视图-正面FRONT', $p3)

# 04 背面
$p4 = "抖音电商详情竖版切片。两款手办背面视角并排站立：左侧{{res:$spaceViews}}太空小鹿背面——圆润白色头盔与白色连体服后背、红色靴子后跟；右侧{{res:$svcViews}}服务小鹿背面——绿色围裙后背、深棕裤子、奶白CRCC圆形底座。背景分别淡淡融入星空与咖啡餐厅。顶部中等字号圆体标题「背面 · BACK」，下方小字号分别标注「太空小鹿」「服务小鹿」。$BG $FONT $STYLE"
$nodes += ,@('04-三视图-背面BACK', $p4)

# 05 侧面
$p5 = "抖音电商详情竖版切片。两款手办侧面视角并排站立：左侧{{res:$spaceViews}}太空小鹿侧面——头盔侧面轮廓、蓝色鹿角侧面、红靴侧面；右侧{{res:$svcViews}}服务小鹿侧面——围裙侧面、鹿角侧面、底座侧面。背景分别淡淡融入星空与咖啡餐厅。顶部中等字号圆体标题「侧面 · SIDE」，下方小字号分别标注「太空小鹿」「服务小鹿」。$BG $FONT $STYLE"
$nodes += ,@('05-三视图-侧面SIDE', $p5)

# 06 尺寸图
$p6 = "抖音电商详情竖版切片。两款迷你手办并排居中站立：{{res:$spaceViews}}太空小鹿在左，{{res:$svcViews}}服务小鹿在右。画面用细引线尺寸标注：高度23mm、宽度10mm、深度7mm；手办旁放一枚1元硬币作为大小参照，标注「约1元硬币大小」。顶部中等字号圆体标题「迷你尺寸 · 掌心大小」，底部小字号正文「高23mm × 宽10mm × 深7mm（手工测量略有误差）」。$BG $FONT $STYLE"
$nodes += ,@('06-尺寸图', $p6)

# 07 产品信息
$p7 = "抖音电商详情竖版切片。画面为一张浅色圆角档案信息卡片，卡片内整齐排列条目：名称「小鹿人系列拼装积木手办」；系列「太空小鹿 / 服务小鹿」；材质「ABS塑胶」；尺寸「高23mm × 宽10mm × 深7mm」；适用人群「6岁及以上」；拼装属性「可拆卸拼装 · 迷你积木手办」。卡片角落摆放{{res:$spaceViews}}太空小鹿与{{res:$svcViews}}服务小鹿小图。顶部中等字号圆体标题「产品信息 · PRODUCT INFORMATION」，条目文字为全篇统一小字号圆体。$BG $STYLE"
$nodes += ,@('07-产品信息', $p7)

foreach ($n in $nodes) {
  $title = $n[0]; $prompt = $n[1]
  $resp = dreamina-canvas node create image --project-id $proj --title $title --mode i2i --model seedream_5.5 --ratio 3:4 --resolution 1.5K --count 1 --prompt $prompt --ref "res:$spaceViews" --ref "res:$svcViews" --resource-source "$spaceViews@$proj" --resource-source "$svcViews@$proj" --non-interactive --format json
  $j = $resp | ConvertFrom-Json
  Write-Output ("{0} => {1}" -f $title, $j.data.node.nodeId)
}

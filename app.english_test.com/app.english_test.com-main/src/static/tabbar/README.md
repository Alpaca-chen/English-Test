# TabBar 图标说明

## 图标要求

微信小程序 tabBar 图标需要满足以下要求：
- 格式：PNG 格式
- 尺寸：建议 81px * 81px（最大 40kb）
- 颜色：未选中状态使用灰色 (#999999)，选中状态使用主题色 (#667eea)

## 当前需要的图标

### 1. 首页图标
- `home.png` - 未选中状态（灰色房子图标）
- `home-active.png` - 选中状态（紫色房子图标）

### 2. 发现图标
- `discover.png` - 未选中状态（灰色指南针图标）
- `discover-active.png` - 选中状态（紫色指南针图标）

### 3. 我的图标
- `mine.png` - 未选中状态（灰色用户图标）
- `mine-active.png` - 选中状态（紫色用户图标）

## 创建图标的方法

### 方法一：使用在线工具转换 SVG 到 PNG
1. 访问 https://cloudconvert.com/svg-to-png
2. 上传当前目录下的 SVG 文件
3. 设置尺寸为 81x81
4. 下载转换后的 PNG 文件

### 方法二：使用 Figma/Sketch 等设计工具
1. 创建 81x81 的画布
2. 绘制图标（使用 #999999 和 #667eea 颜色）
3. 导出为 PNG 格式

### 方法三：使用 iconfont
1. 访问 https://www.iconfont.cn/
2. 搜索并下载合适的图标
3. 使用图片编辑工具调整颜色和尺寸

### 方法四：使用命令行工具（需要安装 ImageMagick）
```bash
# 转换 SVG 到 PNG
magick convert -background none -resize 81x81 home.svg home.png
```

## 临时解决方案

如果暂时没有 PNG 图标，可以：
1. 使用 emoji 表情（在 pages.json 中使用 text 字段）
2. 使用纯文字导航
3. 从 iconfont 下载现成的图标

/**
 * SVG 转 PNG 脚本
 * 
 * 使用方法：
 * 1. 安装依赖：npm install sharp --save-dev
 * 2. 运行脚本：node scripts/convert-svg-to-png.js
 * 
 * 注意：此脚本需要 sharp 库支持
 */

const fs = require('fs');
const path = require('path');

console.log('SVG 转 PNG 工具');
console.log('================');
console.log('');
console.log('由于 sharp 库可能未安装，请使用以下方法之一创建 PNG 图标：');
console.log('');
console.log('方法 1: 在线转换');
console.log('  访问: https://cloudconvert.com/svg-to-png');
console.log('  上传 src/static/tabbar/ 目录下的 SVG 文件');
console.log('  设置尺寸为 81x81px');
console.log('  下载并保存到同一目录');
console.log('');
console.log('方法 2: 使用设计工具');
console.log('  使用 Figma、Sketch 或 Photoshop');
console.log('  创建 81x81px 的画布');
console.log('  导出为 PNG 格式');
console.log('');
console.log('方法 3: 下载现成图标');
console.log('  访问: https://www.iconfont.cn/');
console.log('  搜索: home、discover、user');
console.log('  下载 PNG 格式（81x81px）');
console.log('');
console.log('需要创建的图标文件：');
console.log('  - home.png (灰色 #999999)');
console.log('  - home-active.png (紫色 #667eea)');
console.log('  - discover.png (灰色 #999999)');
console.log('  - discover-active.png (紫色 #667eea)');
console.log('  - mine.png (灰色 #999999)');
console.log('  - mine-active.png (紫色 #667eea)');
console.log('');

// 检查是否已有 PNG 文件
const tabbarDir = path.join(__dirname, '../src/static/tabbar');
const requiredFiles = [
  'home.png',
  'home-active.png',
  'discover.png',
  'discover-active.png',
  'mine.png',
  'mine-active.png'
];

console.log('检查现有文件：');
requiredFiles.forEach(file => {
  const filePath = path.join(tabbarDir, file);
  const exists = fs.existsSync(filePath);
  console.log(`  ${exists ? '✓' : '✗'} ${file}`);
});

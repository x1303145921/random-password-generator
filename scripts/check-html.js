#!/usr/bin/env node
/**
 * check-html.js — 校验 src/index.html 内联 JS 语法（CI 用）
 * 用法：node scripts/check-html.js [路径]
 */
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const htmlPath = path.resolve(process.argv[2] || "src/index.html");
if (!fs.existsSync(htmlPath)) {
  console.error(`✗ 找不到 ${htmlPath}`);
  process.exit(1);
}

const html = fs.readFileSync(htmlPath, "utf8");
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);

if (scripts.length === 0) {
  console.error("✗ 未找到内联 <script> 块");
  process.exit(1);
}

let failed = false;
scripts.forEach((code, i) => {
  try {
    new vm.Script(code, { filename: `inline-script-${i + 1}.js` });
    console.log(`✓ 内联脚本 ${i + 1}/${scripts.length} 语法通过`);
  } catch (e) {
    failed = true;
    console.error(`✗ 内联脚本 ${i + 1}/${scripts.length} 语法错误:`);
    console.error("  " + e.message);
  }
});

process.exit(failed ? 1 : 0);

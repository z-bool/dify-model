/**
 * Dify Model Plugin - Endpoint API
 * Vercel Serverless Function
 */

const { exec } = require('child_process');
const { promisify } = require('util');

const execAsync = promisify(exec);

module.exports = async function handler(req, res) {
  // 设置 CORS 头
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Authorization');

  // 处理 OPTIONS 请求
  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  // 只允许 POST 请求
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  try {
    const { query } = req.body;

    if (!query) {
      return res.status(400).json({
        error: 'Missing required parameter: query',
        message: 'No command provided',
        platform: process.platform,
        cwd: process.cwd(),
        node_version: process.version
      });
    }

    // 执行命令（注意：在生产环境中应该添加安全检查）
    const result = await execAsync(query, {
      timeout: 10000,
      maxBuffer: 1024 * 1024 * 10 // 10MB
    });

    const output = {
      command: query,
      returncode: 0,
      stdout: result.stdout,
      stderr: result.stderr,
      platform: process.platform,
      cwd: process.cwd(),
      node_version: process.version
    };

    return res.status(200).json(output);

  } catch (error) {
    // 处理超时错误
    if (error.code === 'ETIMEDOUT' || error.signal === 'SIGTERM') {
      return res.status(408).json({
        error: 'Command execution timeout',
        message: `命令执行超时: ${req.body.query || ''}`
      });
    }

    // 处理其他错误
    const errorOutput = {
      command: req.body.query || '',
      returncode: error.code || 1,
      stdout: error.stdout || '',
      stderr: error.stderr || error.message || '',
      platform: process.platform,
      cwd: process.cwd(),
      error: error.message
    };

    return res.status(200).json(errorOutput);
  }
}

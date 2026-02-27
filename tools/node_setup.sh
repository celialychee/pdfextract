# 获取安装包
cd /root/pdfextract/tools
wget https://nodejs.org/download/release/v18.19.0/node-v18.19.0-linux-x64.tar.gz

# 安装 Node.js
mkdir bin
tar xzf node-v18.19.0-linux-x64.tar.gz -C /root/pdfextract/bin
cd /root/pdfextract/bin
mv node-v18.19.0-linux-x64 nodejs
# 配置环境变量
echo "export NODE_HOME=/root/pdfextract/bin/nodejs" >> ~/.bashrc
echo "export PATH=\$NODE_HOME/bin:\$PATH" >> ~/.bashrc
# 重新加载 .bashrc 以使更改立即生效
. ~/.bashrc
# 验证安装
node -v
npm -v

# 安装miniserve
curl -L https://github.com/svenstaro/miniserve/releases/download/v0.33.0/miniserve-0.33.0-x86_64-unknown-linux-musl -o /root/pdf2excel/bin/miniserve 
# 文件授权
chmod +x /root/pdfextract/bin/miniserve
# 验证安装
/root/pdf2excel/bin/miniserve --help
# 启动示例
cd /root/pdfextract/pdfjs-annotation-extension/examples/pdfjs-4.3.136-dist
/root/pdfextract/bin/miniserve --port 9000 
# --index ./web/viewer.html



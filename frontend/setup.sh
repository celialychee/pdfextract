cd ~/pdfextract/frontend
npm install
npm run dev


# 打印树状图
find . -type d | sed -e 's/[^-][^\/]*\// |/g' -e 's/|\([^ ]\)/|-\1/'


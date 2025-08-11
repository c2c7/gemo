# 腾讯云图像识别 API 测试项目

## 功能
- 图像标签识别（TIaa DetectLabel）：支持图片 URL 与本地文件。

## 环境准备
- Python 3.9+
- 安装依赖：

```powershell
python -m pip install -r requirements.txt
```

- 配置环境变量（可用 .env 文件放在项目根目录）：
```
TENCENTCLOUD_SECRET_ID=你的SecretId
TENCENTCLOUD_SECRET_KEY=你的SecretKey
TENCENTCLOUD_REGION=ap-guangzhou
```

## 使用
- URL 识别：
```powershell
python .\main.py detect-label --image-url "https://example.com/image.jpg"
```

- 本地图片识别：
```powershell
python .\main.py detect-label --image-path "D:\path\to\image.jpg"
```

## 说明
- 端点：`tiia.tencentcloudapi.com`
- 地域示例：`ap-guangzhou`

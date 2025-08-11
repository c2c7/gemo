import os
import argparse
import base64
import json
from typing import Optional

from dotenv import load_dotenv
from tencentcloud.common import credential
from tencentcloud.common.profile.client_profile import ClientProfile
from tencentcloud.common.profile.http_profile import HttpProfile
from tencentcloud.tiia.v20190529 import tiia_client, models
from tencentcloud.common.exception.tencent_cloud_sdk_exception import TencentCloudSDKException


load_dotenv()


def create_tiia_client() -> tiia_client.TiiaClient:
    """根据环境变量创建并返回 TIaa 客户端。

    需要的环境变量：
    - TENCENTCLOUD_SECRET_ID
    - TENCENTCLOUD_SECRET_KEY
    - TENCENTCLOUD_REGION（可选，默认 ap-guangzhou）
    """
    secret_id = os.getenv("TENCENTCLOUD_SECRET_ID")
    secret_key = os.getenv("TENCENTCLOUD_SECRET_KEY")
    region = os.getenv("TENCENTCLOUD_REGION", "ap-guangzhou")

    if not secret_id or not secret_key:
        raise ValueError("未配置密钥，请设置环境变量 TENCENTCLOUD_SECRET_ID / TENCENTCLOUD_SECRET_KEY 或在 .env 中配置")

    cred = credential.Credential(secret_id, secret_key)

    http_profile = HttpProfile()
    http_profile.endpoint = "tiia.tencentcloudapi.com"

    client_profile = ClientProfile()
    client_profile.httpProfile = http_profile

    return tiia_client.TiiaClient(cred, region, client_profile)


def detect_label(image_url: Optional[str], image_path: Optional[str]) -> None:
    """调用腾讯云图像标签识别（DetectLabel）。

    优先使用 image_url；若未提供且提供了 image_path，则读取本地图片并转为 Base64。
    """
    if not image_url and not image_path:
        raise ValueError("请提供 --image-url 或 --image-path 参数")

    try:
        client = create_tiia_client()
        req = models.DetectLabelRequest()

        if image_url:
            req.ImageUrl = image_url
        else:
            if not os.path.exists(image_path):
                raise FileNotFoundError(f"文件未找到：{image_path}")
            with open(image_path, "rb") as f:
                image_data = f.read()
            req.ImageBase64 = base64.b64encode(image_data).decode("utf-8")

        resp = client.DetectLabel(req)
        # 友好打印 JSON，保留中文
        print(json.dumps(json.loads(resp.to_json_string()), ensure_ascii=False, indent=2))

    except TencentCloudSDKException as sdk_err:
        print(f"腾讯云 SDK 异常：{sdk_err}")
    except Exception as e:
        print(f"发生错误：{e}")


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="腾讯云图像识别 API 测试项目")
    subparsers = parser.add_subparsers(dest="command")

    detect_parser = subparsers.add_parser("detect-label", help="图像标签识别（DetectLabel）")
    detect_parser.add_argument("--image-url", type=str, help="待识别图片的 URL")
    detect_parser.add_argument("--image-path", type=str, help="待识别本地图片路径")

    return parser


def main() -> None:
    parser = build_arg_parser()
    args = parser.parse_args()

    if args.command == "detect-label":
        detect_label(image_url=args.image_url, image_path=args.image_path)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Proxy Module - URL Masking
Chuyển hướng request đến server thật mà không thay đổi URL
"""

import requests
from flask import request, Response
from urllib.parse import urljoin
from config import Config

class ProxyHandler:
    """Xử lý proxy reverse"""
    
    def __init__(self, target_url: str):
        self.target_url = target_url.rstrip('/')
        self.session = requests.Session()
        
        # Cấu hình session
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def proxy_request(self, path: str = ''):
        """Chuyển tiếp request đến server thật"""
        # Xây dựng URL đích
        target = f"{self.target_url}/{path.lstrip('/')}"
        
        # Lấy dữ liệu từ request
        method = request.method
        headers = {k: v for k, v in request.headers if k.lower() not in ['host', 'content-length']}
        data = request.get_data()
        cookies = request.cookies
        
        try:
            # Gửi request đến server thật
            resp = self.session.request(
                method=method,
                url=target,
                headers=headers,
                data=data,
                cookies=cookies,
                allow_redirects=False,
                timeout=30
            )
            
            # Tạo response
            response = Response(
                resp.content,
                status=resp.status_code,
                headers=dict(resp.headers)
            )
            
            # Copy cookies
            for cookie in resp.cookies:
                response.set_cookie(
                    cookie.name,
                    cookie.value,
                    domain=cookie.domain,
                    path=cookie.path,
                    expires=cookie.expires,
                    secure=cookie.secure,
                    httponly=cookie.has_nonstandard_attr('HttpOnly')
                )
            
            return response
            
        except requests.exceptions.RequestException as e:
            return Response(
                f"Proxy error: {str(e)}",
                status=502,
                headers={'Content-Type': 'text/plain'}
            )

# Khởi tạo proxy
proxy = ProxyHandler(Config.REAL_SERVER_URL)
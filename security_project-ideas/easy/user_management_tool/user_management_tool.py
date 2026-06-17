#!/usr/bin/env python3
"""
User Management Tool - Quản lý người dùng toàn diện

Usage:
    python user_manager.py [options]

Options:
    -h, --help              Hiển thị hướng dẫn sử dụng
    -v, --version           Hiển thị phiên bản
    
    # Quản lý user
    --add USER              Thêm user mới
    --delete USER           Xóa user
    --modify USER           Sửa thông tin user
    --list                  Liệt kê tất cả user
    --search PATTERN        Tìm kiếm user theo pattern
    --show USER             Hiển thị chi tiết user
    
    # Quản lý nhóm
    --group-add GROUP       Thêm nhóm mới
    --group-delete GROUP    Xóa nhóm
    --group-list            Liệt kê tất cả nhóm
    --group-show GROUP      Hiển thị chi tiết nhóm
    
    # Phân quyền
    --add-user-to-group USER GROUP    Thêm user vào nhóm
    --remove-user-from-group USER GROUP  Xóa user khỏi nhóm
    
    # Cài đặt
    --config                Mở file cấu hình
    --reset-password USER   Đặt lại mật khẩu
    --lock USER             Khóa tài khoản
    --unlock USER           Mở khóa tài khoản
    --expire USER [DAYS]    Đặt hạn sử dụng tài khoản
    
    # Import/Export
    --import FILE           Import user từ file CSV/JSON
    --export [FILE]         Export user ra file CSV/JSON
    
    # Logs
    --logs                  Xem log hoạt động
    --logs-clear            Xóa log
"""

import os
import sys
import json
import csv
import datetime
import hashlib
import secrets
import string
import argparse
import getpass
from typing import Dict, List, Optional, Any, Set
from dataclasses import dataclass, asdict, field
from pathlib import Path

# --- Constants ---
VERSION = "2.0.0"
CONFIG_DIR = os.path.expanduser("~/.usermanager")
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")
USERS_FILE = os.path.join(CONFIG_DIR, "users.json")
GROUPS_FILE = os.path.join(CONFIG_DIR, "groups.json")
LOGS_FILE = os.path.join(CONFIG_DIR, "logs.json")
PERMISSIONS_FILE = os.path.join(CONFIG_DIR, "permissions.json")

# --- Colors ---
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'

# --- Data Models ---
@dataclass
class User:
    username: str
    password_hash: str
    full_name: str
    email: str
    groups: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.datetime.now().isoformat())
    last_login: Optional[str] = None
    is_active: bool = True
    is_locked: bool = False
    expire_date: Optional[str] = None
    failed_attempts: int = 0
    permissions: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict:
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'User':
        return cls(**data)

@dataclass
class Group:
    name: str
    description: str
    members: List[str] = field(default_factory=list)
    permissions: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.datetime.now().isoformat())
    
    def to_dict(self) -> Dict:
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Group':
        return cls(**data)

# --- Main Class ---
class UserManager:
    """Lớp quản lý người dùng chính"""
    
    def __init__(self):
        self.ensure_config_dir()
        self.users: Dict[str, User] = {}
        self.groups: Dict[str, Group] = {}
        self.logs: List[Dict] = []
        self.load_data()
    
    def ensure_config_dir(self):
        """Tạo thư mục cấu hình nếu chưa tồn tại"""
        os.makedirs(CONFIG_DIR, exist_ok=True)
    
    def load_data(self):
        """Tải dữ liệu từ file"""
        # Tải users
        if os.path.exists(USERS_FILE):
            try:
                with open(USERS_FILE, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.users = {k: User.from_dict(v) for k, v in data.items()}
            except:
                self.users = {}
        else:
            # Tạo user admin mặc định
            self._create_default_admin()
        
        # Tải groups
        if os.path.exists(GROUPS_FILE):
            try:
                with open(GROUPS_FILE, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.groups = {k: Group.from_dict(v) for k, v in data.items()}
            except:
                self.groups = {}
        else:
            # Tạo group mặc định
            self._create_default_groups()
        
        # Tải logs
        if os.path.exists(LOGS_FILE):
            try:
                with open(LOGS_FILE, 'r', encoding='utf-8') as f:
                    self.logs = json.load(f)
            except:
                self.logs = []
        
        # Tải permissions
        if os.path.exists(PERMISSIONS_FILE):
            try:
                with open(PERMISSIONS_FILE, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    # Áp dụng permissions cho users
                    for username, perms in data.items():
                        if username in self.users:
                            self.users[username].permissions = perms
            except:
                pass
    
    def save_data(self):
        """Lưu dữ liệu vào file"""
        # Lưu users
        with open(USERS_FILE, 'w', encoding='utf-8') as f:
            json.dump({k: v.to_dict() for k, v in self.users.items()}, f, indent=2, ensure_ascii=False)
        
        # Lưu groups
        with open(GROUPS_FILE, 'w', encoding='utf-8') as f:
            json.dump({k: v.to_dict() for k, v in self.groups.items()}, f, indent=2, ensure_ascii=False)
        
        # Lưu logs
        with open(LOGS_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.logs[-1000:], f, indent=2, ensure_ascii=False)  # Chỉ giữ 1000 log gần nhất
        
        # Lưu permissions
        perms = {username: user.permissions for username, user in self.users.items() if user.permissions}
        with open(PERMISSIONS_FILE, 'w', encoding='utf-8') as f:
            json.dump(perms, f, indent=2, ensure_ascii=False)
    
    def _create_default_admin(self):
        """Tạo admin mặc định"""
        admin_password = self.hash_password("admin123")
        admin = User(
            username="admin",
            password_hash=admin_password,
            full_name="Administrator",
            email="admin@localhost",
            groups=["admin"],
            permissions=["*"]  # Tất cả quyền
        )
        self.users["admin"] = admin
        self.save_data()
        self.log_action("system", "Created default admin user")
        print(f"{Colors.GREEN}✅ Đã tạo user admin mặc định{Colors.RESET}")
        print(f"{Colors.YELLOW}📝 Username: admin{Colors.RESET}")
        print(f"{Colors.YELLOW}📝 Password: admin123{Colors.RESET}")
        print(f"{Colors.RED}⚠️  Vui lòng đổi mật khẩu ngay sau khi đăng nhập!{Colors.RESET}")
    
    def _create_default_groups(self):
        """Tạo các group mặc định"""
        groups = [
            Group("admin", "Quản trị viên", permissions=["*"]),
            Group("manager", "Quản lý", permissions=["user.list", "user.view", "group.list"]),
            Group("user", "Người dùng thông thường", permissions=["user.view"]),
            Group("guest", "Khách", permissions=[])
        ]
        for group in groups:
            self.groups[group.name] = group
        self.save_data()
    
    def hash_password(self, password: str) -> str:
        """Mã hóa mật khẩu"""
        salt = secrets.token_hex(16)
        return hashlib.sha256((salt + password).encode()).hexdigest() + ":" + salt
    
    def verify_password(self, password: str, password_hash: str) -> bool:
        """Xác thực mật khẩu"""
        try:
            hash_part, salt = password_hash.split(":")
            return hash_part == hashlib.sha256((salt + password).encode()).hexdigest()
        except:
            return False
    
    def generate_password(self, length: int = 12) -> str:
        """Tạo mật khẩu ngẫu nhiên"""
        alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
        return ''.join(secrets.choice(alphabet) for _ in range(length))
    
    def log_action(self, user: str, action: str, details: str = ""):
        """Ghi log hoạt động"""
        log_entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "user": user,
            "action": action,
            "details": details
        }
        self.logs.append(log_entry)
        self.save_data()
    
    # ==================================================================
    # User Management Functions
    # ==================================================================
    
    def add_user(self, username: str, full_name: str, email: str, 
                password: Optional[str] = None, groups: List[str] = None,
                permissions: List[str] = None) -> bool:
        """Thêm user mới"""
        if username in self.users:
            print(f"{Colors.RED}❌ User '{username}' đã tồn tại!{Colors.RESET}")
            return False
        
        if not password:
            password = self.generate_password()
        
        password_hash = self.hash_password(password)
        
        user = User(
            username=username,
            password_hash=password_hash,
            full_name=full_name,
            email=email,
            groups=groups or ["user"],
            permissions=permissions or []
        )
        
        self.users[username] = user
        self.save_data()
        self.log_action("system", f"Added user: {username}", f"Groups: {groups}")
        
        print(f"{Colors.GREEN}✅ Đã thêm user thành công!{Colors.RESET}")
        print(f"{Colors.YELLOW}📝 Username: {username}{Colors.RESET}")
        print(f"{Colors.YELLOW}📝 Password: {password}{Colors.RESET}")
        print(f"{Colors.YELLOW}📝 Groups: {', '.join(user.groups)}{Colors.RESET}")
        return True
    
    def delete_user(self, username: str, force: bool = False) -> bool:
        """Xóa user"""
        if username not in self.users:
            print(f"{Colors.RED}❌ User '{username}' không tồn tại!{Colors.RESET}")
            return False
        
        if username == "admin" and not force:
            print(f"{Colors.RED}❌ Không thể xóa user admin!{Colors.RESET}")
            return False
        
        # Xóa user khỏi groups
        for group in self.groups.values():
            if username in group.members:
                group.members.remove(username)
        
        del self.users[username]
        self.save_data()
        self.log_action("system", f"Deleted user: {username}")
        
        print(f"{Colors.GREEN}✅ Đã xóa user '{username}'{Colors.RESET}")
        return True
    
    def modify_user(self, username: str, full_name: str = None, 
                   email: str = None, groups: List[str] = None) -> bool:
        """Sửa thông tin user"""
        if username not in self.users:
            print(f"{Colors.RED}❌ User '{username}' không tồn tại!{Colors.RESET}")
            return False
        
        user = self.users[username]
        
        if full_name:
            user.full_name = full_name
        if email:
            user.email = email
        if groups is not None:
            # Cập nhật groups
            for group in self.groups.values():
                if username in group.members:
                    group.members.remove(username)
            for group_name in groups:
                if group_name in self.groups:
                    self.groups[group_name].members.append(username)
            user.groups = groups
        
        self.save_data()
        self.log_action("system", f"Modified user: {username}")
        
        print(f"{Colors.GREEN}✅ Đã cập nhật thông tin user '{username}'{Colors.RESET}")
        return True
    
    def reset_password(self, username: str) -> bool:
        """Đặt lại mật khẩu"""
        if username not in self.users:
            print(f"{Colors.RED}❌ User '{username}' không tồn tại!{Colors.RESET}")
            return False
        
        new_password = self.generate_password()
        self.users[username].password_hash = self.hash_password(new_password)
        self.save_data()
        self.log_action("system", f"Reset password for user: {username}")
        
        print(f"{Colors.GREEN}✅ Đã đặt lại mật khẩu cho '{username}'{Colors.RESET}")
        print(f"{Colors.YELLOW}📝 Mật khẩu mới: {new_password}{Colors.RESET}")
        return True
    
    def list_users(self, filter_active: bool = False) -> List[User]:
        """Liệt kê tất cả user"""
        if filter_active:
            users = [u for u in self.users.values() if u.is_active]
        else:
            users = list(self.users.values())
        
        return sorted(users, key=lambda x: x.username)
    
    def search_users(self, pattern: str) -> List[User]:
        """Tìm kiếm user"""
        pattern = pattern.lower()
        results = []
        for user in self.users.values():
            if (pattern in user.username.lower() or
                pattern in user.full_name.lower() or
                pattern in user.email.lower()):
                results.append(user)
        return results
    
    def show_user(self, username: str) -> Optional[User]:
        """Hiển thị chi tiết user"""
        return self.users.get(username)
    
    def lock_user(self, username: str) -> bool:
        """Khóa tài khoản user"""
        if username not in self.users:
            print(f"{Colors.RED}❌ User '{username}' không tồn tại!{Colors.RESET}")
            return False
        
        self.users[username].is_locked = True
        self.save_data()
        self.log_action("system", f"Locked user: {username}")
        
        print(f"{Colors.GREEN}✅ Đã khóa tài khoản '{username}'{Colors.RESET}")
        return True
    
    def unlock_user(self, username: str) -> bool:
        """Mở khóa tài khoản user"""
        if username not in self.users:
            print(f"{Colors.RED}❌ User '{username}' không tồn tại!{Colors.RESET}")
            return False
        
        self.users[username].is_locked = False
        self.users[username].failed_attempts = 0
        self.save_data()
        self.log_action("system", f"Unlocked user: {username}")
        
        print(f"{Colors.GREEN}✅ Đã mở khóa tài khoản '{username}'{Colors.RESET}")
        return True
    
    def expire_user(self, username: str, days: int) -> bool:
        """Đặt hạn sử dụng tài khoản"""
        if username not in self.users:
            print(f"{Colors.RED}❌ User '{username}' không tồn tại!{Colors.RESET}")
            return False
        
        if days <= 0:
            self.users[username].expire_date = None
            print(f"{Colors.GREEN}✅ Đã xóa hạn sử dụng cho '{username}'{Colors.RESET}")
        else:
            expire_date = datetime.datetime.now() + datetime.timedelta(days=days)
            self.users[username].expire_date = expire_date.isoformat()
            print(f"{Colors.GREEN}✅ Đã đặt hạn sử dụng cho '{username}' là {days} ngày{Colors.RESET}")
        
        self.save_data()
        self.log_action("system", f"Expire user: {username}", f"Days: {days}")
        return True
    
    # ==================================================================
    # Group Management Functions
    # ==================================================================
    
    def add_group(self, name: str, description: str = "", 
                 permissions: List[str] = None) -> bool:
        """Thêm nhóm mới"""
        if name in self.groups:
            print(f"{Colors.RED}❌ Nhóm '{name}' đã tồn tại!{Colors.RESET}")
            return False
        
        group = Group(
            name=name,
            description=description,
            permissions=permissions or []
        )
        
        self.groups[name] = group
        self.save_data()
        self.log_action("system", f"Added group: {name}")
        
        print(f"{Colors.GREEN}✅ Đã thêm nhóm '{name}'{Colors.RESET}")
        return True
    
    def delete_group(self, name: str) -> bool:
        """Xóa nhóm"""
        if name not in self.groups:
            print(f"{Colors.RED}❌ Nhóm '{name}' không tồn tại!{Colors.RESET}")
            return False
        
        # Xóa group khỏi users
        for user in self.users.values():
            if name in user.groups:
                user.groups.remove(name)
        
        del self.groups[name]
        self.save_data()
        self.log_action("system", f"Deleted group: {name}")
        
        print(f"{Colors.GREEN}✅ Đã xóa nhóm '{name}'{Colors.RESET}")
        return True
    
    def list_groups(self) -> List[Group]:
        """Liệt kê tất cả nhóm"""
        return sorted(self.groups.values(), key=lambda x: x.name)
    
    def show_group(self, name: str) -> Optional[Group]:
        """Hiển thị chi tiết nhóm"""
        return self.groups.get(name)
    
    def add_user_to_group(self, username: str, group_name: str) -> bool:
        """Thêm user vào nhóm"""
        if username not in self.users:
            print(f"{Colors.RED}❌ User '{username}' không tồn tại!{Colors.RESET}")
            return False
        
        if group_name not in self.groups:
            print(f"{Colors.RED}❌ Nhóm '{group_name}' không tồn tại!{Colors.RESET}")
            return False
        
        if group_name not in self.users[username].groups:
            self.users[username].groups.append(group_name)
            if username not in self.groups[group_name].members:
                self.groups[group_name].members.append(username)
            self.save_data()
            self.log_action("system", f"Added user {username} to group {group_name}")
            print(f"{Colors.GREEN}✅ Đã thêm user '{username}' vào nhóm '{group_name}'{Colors.RESET}")
        else:
            print(f"{Colors.YELLOW}⚠️  User '{username}' đã thuộc nhóm '{group_name}'{Colors.RESET}")
        
        return True
    
    def remove_user_from_group(self, username: str, group_name: str) -> bool:
        """Xóa user khỏi nhóm"""
        if username not in self.users:
            print(f"{Colors.RED}❌ User '{username}' không tồn tại!{Colors.RESET}")
            return False
        
        if group_name not in self.groups:
            print(f"{Colors.RED}❌ Nhóm '{group_name}' không tồn tại!{Colors.RESET}")
            return False
        
        if group_name in self.users[username].groups:
            self.users[username].groups.remove(group_name)
            if username in self.groups[group_name].members:
                self.groups[group_name].members.remove(username)
            self.save_data()
            self.log_action("system", f"Removed user {username} from group {group_name}")
            print(f"{Colors.GREEN}✅ Đã xóa user '{username}' khỏi nhóm '{group_name}'{Colors.RESET}")
        else:
            print(f"{Colors.YELLOW}⚠️  User '{username}' không thuộc nhóm '{group_name}'{Colors.RESET}")
        
        return True
    
    # ==================================================================
    # Permission Management
    # ==================================================================
    
    def add_permission(self, username: str, permission: str) -> bool:
        """Thêm quyền cho user"""
        if username not in self.users:
            print(f"{Colors.RED}❌ User '{username}' không tồn tại!{Colors.RESET}")
            return False
        
        if permission not in self.users[username].permissions:
            self.users[username].permissions.append(permission)
            self.save_data()
            self.log_action("system", f"Added permission {permission} to user {username}")
            print(f"{Colors.GREEN}✅ Đã thêm quyền '{permission}' cho '{username}'{Colors.RESET}")
        else:
            print(f"{Colors.YELLOW}⚠️  User '{username}' đã có quyền '{permission}'{Colors.RESET}")
        
        return True
    
    def remove_permission(self, username: str, permission: str) -> bool:
        """Xóa quyền của user"""
        if username not in self.users:
            print(f"{Colors.RED}❌ User '{username}' không tồn tại!{Colors.RESET}")
            return False
        
        if permission in self.users[username].permissions:
            self.users[username].permissions.remove(permission)
            self.save_data()
            self.log_action("system", f"Removed permission {permission} from user {username}")
            print(f"{Colors.GREEN}✅ Đã xóa quyền '{permission}' của '{username}'{Colors.RESET}")
        else:
            print(f"{Colors.YELLOW}⚠️  User '{username}' không có quyền '{permission}'{Colors.RESET}")
        
        return True
    
    def list_permissions(self, username: str) -> List[str]:
        """Liệt kê quyền của user"""
        if username not in self.users:
            print(f"{Colors.RED}❌ User '{username}' không tồn tại!{Colors.RESET}")
            return []
        
        # Lấy quyền từ user và groups
        user_perms = set(self.users[username].permissions)
        for group_name in self.users[username].groups:
            if group_name in self.groups:
                user_perms.update(self.groups[group_name].permissions)
        
        return sorted(list(user_perms))
    
    def has_permission(self, username: str, permission: str) -> bool:
        """Kiểm tra user có quyền không"""
        if username not in self.users:
            return False
        
        # Admin có tất cả quyền
        if 'admin' in self.users[username].groups or '*' in self.users[username].permissions:
            return True
        
        permissions = self.list_permissions(username)
        return permission in permissions or '*' in permissions
    
    # ==================================================================
    # Import/Export Functions
    # ==================================================================
    
    def import_users(self, file_path: str) -> bool:
        """Import user từ file"""
        try:
            file_ext = os.path.splitext(file_path)[1].lower()
            
            if file_ext == '.json':
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    for user_data in data:
                        self.add_user(
                            username=user_data.get('username'),
                            full_name=user_data.get('full_name', ''),
                            email=user_data.get('email', ''),
                            password=user_data.get('password'),
                            groups=user_data.get('groups', ['user'])
                        )
            elif file_ext == '.csv':
                with open(file_path, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        self.add_user(
                            username=row.get('username'),
                            full_name=row.get('full_name', ''),
                            email=row.get('email', ''),
                            password=row.get('password'),
                            groups=row.get('groups', 'user').split(',')
                        )
            else:
                print(f"{Colors.RED}❌ Định dạng file không hỗ trợ!{Colors.RESET}")
                return False
            
            print(f"{Colors.GREEN}✅ Import thành công!{Colors.RESET}")
            return True
            
        except Exception as e:
            print(f"{Colors.RED}❌ Lỗi import: {e}{Colors.RESET}")
            return False
    
    def export_users(self, file_path: str = None) -> bool:
        """Export user ra file"""
        if not file_path:
            file_path = os.path.join(CONFIG_DIR, f"users_export_{datetime.datetime.now().strftime('%Y%m%d')}.json")
        
        try:
            data = [user.to_dict() for user in self.users.values()]
            
            file_ext = os.path.splitext(file_path)[1].lower()
            if file_ext == '.json':
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
            elif file_ext == '.csv':
                with open(file_path, 'w', encoding='utf-8', newline='') as f:
                    if data:
                        writer = csv.DictWriter(f, fieldnames=data[0].keys())
                        writer.writeheader()
                        writer.writerows(data)
            else:
                print(f"{Colors.RED}❌ Định dạng file không hỗ trợ!{Colors.RESET}")
                return False
            
            print(f"{Colors.GREEN}✅ Export thành công ra file: {file_path}{Colors.RESET}")
            return True
            
        except Exception as e:
            print(f"{Colors.RED}❌ Lỗi export: {e}{Colors.RESET}")
            return False
    
    # ==================================================================
    # Display Functions
    # ==================================================================
    
    def display_users(self, users: List[User] = None):
        """Hiển thị danh sách user dạng bảng"""
        if users is None:
            users = list(self.users.values())
        
        if not users:
            print(f"{Colors.YELLOW}📭 Không có user nào.{Colors.RESET}")
            return
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN} DANH SÁCH NGƯỜI DÙNG ({len(users)}){Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        
        # Header
        print(f"{Colors.BOLD}{'Username':<15} {'Full Name':<20} {'Email':<25} {'Groups':<15} {'Status':<10}{Colors.RESET}")
        print(f"{'-'*80}")
        
        for user in sorted(users, key=lambda x: x.username):
            status = []
            if not user.is_active:
                status.append(f"{Colors.RED}Inactive{Colors.RESET}")
            if user.is_locked:
                status.append(f"{Colors.RED}Locked{Colors.RESET}")
            if user.expire_date and datetime.datetime.fromisoformat(user.expire_date) < datetime.datetime.now():
                status.append(f"{Colors.RED}Expired{Colors.RESET}")
            if not status:
                status.append(f"{Colors.GREEN}Active{Colors.RESET}")
            
            groups = ', '.join(user.groups) if user.groups else '-'
            print(f"{user.username:<15} {user.full_name[:20]:<20} {user.email[:25]:<25} {groups[:15]:<15} {status[0]}")
        
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")
    
    def display_groups(self):
        """Hiển thị danh sách nhóm dạng bảng"""
        groups = list(self.groups.values())
        
        if not groups:
            print(f"{Colors.YELLOW}📭 Không có nhóm nào.{Colors.RESET}")
            return
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN} DANH SÁCH NHÓM ({len(groups)}){Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        
        print(f"{Colors.BOLD}{'Name':<15} {'Description':<30} {'Members':<15} {'Permissions'}{Colors.RESET}")
        print(f"{'-'*80}")
        
        for group in sorted(groups, key=lambda x: x.name):
            members_count = len(group.members)
            perms_count = len(group.permissions)
            print(f"{group.name:<15} {group.description[:30]:<30} {members_count:<15} {perms_count}")
        
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")
    
    def display_user_detail(self, username: str):
        """Hiển thị chi tiết user"""
        user = self.users.get(username)
        if not user:
            print(f"{Colors.RED}❌ User '{username}' không tồn tại!{Colors.RESET}")
            return
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN} THÔNG TIN CHI TIẾT USER{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        
        print(f"{Colors.BOLD}Username:{Colors.RESET} {user.username}")
        print(f"{Colors.BOLD}Full Name:{Colors.RESET} {user.full_name}")
        print(f"{Colors.BOLD}Email:{Colors.RESET} {user.email}")
        print(f"{Colors.BOLD}Groups:{Colors.RESET} {', '.join(user.groups) if user.groups else '-'}")
        print(f"{Colors.BOLD}Permissions:{Colors.RESET} {', '.join(self.list_permissions(username)) if self.list_permissions(username) else '-'}")
        print(f"{Colors.BOLD}Created:{Colors.RESET} {user.created_at}")
        print(f"{Colors.BOLD}Last Login:{Colors.RESET} {user.last_login or 'Never'}")
        print(f"{Colors.BOLD}Status:{Colors.RESET} {'Active' if user.is_active else 'Inactive'}")
        print(f"{Colors.BOLD}Locked:{Colors.RESET} {'Yes' if user.is_locked else 'No'}")
        print(f"{Colors.BOLD}Expire Date:{Colors.RESET} {user.expire_date or 'Never'}")
        print(f"{Colors.BOLD}Failed Attempts:{Colors.RESET} {user.failed_attempts}")
        
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")
    
    def display_logs(self, limit: int = 20):
        """Hiển thị log"""
        if not self.logs:
            print(f"{Colors.YELLOW}📭 Không có log nào.{Colors.RESET}")
            return
        
        logs = self.logs[-limit:]
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN} LOG HOẠT ĐỘNG ({len(logs)}){Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        
        for log in logs:
            time = log.get('timestamp', '')[:19]
            user = log.get('user', 'system')
            action = log.get('action', '')
            details = log.get('details', '')
            
            print(f"[{time}] {Colors.BOLD}{user:<10}{Colors.RESET} {action:<20} {details}")
        
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")

# ==================================================================
# CLI Interface
# ==================================================================

def interactive_mode():
    """Chế độ tương tác"""
    manager = UserManager()
    
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*60}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN} USER MANAGEMENT TOOL v{VERSION}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'='*60}{Colors.RESET}")
    print(f"{Colors.YELLOW}💡 Nhập 'help' để xem danh sách lệnh{Colors.RESET}")
    print(f"{Colors.YELLOW}💡 Nhập 'exit' hoặc 'quit' để thoát{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'='*60}{Colors.RESET}\n")
    
    while True:
        try:
            cmd = input(f"{Colors.BOLD}{Colors.GREEN}usermanager>{Colors.RESET} ").strip()
            
            if not cmd:
                continue
            
            parts = cmd.split()
            command = parts[0].lower()
            args = parts[1:]
            
            if command in ['exit', 'quit', 'q']:
                print(f"{Colors.GREEN}👋 Tạm biệt!{Colors.RESET}")
                break
            
            elif command == 'help':
                print(f"""
{Colors.BOLD}DANH SÁCH LỆNH:{Colors.RESET}
  
  {Colors.CYAN}Quản lý user:{Colors.RESET}
    add <username> [full_name] [email]     - Thêm user mới
    delete <username>                      - Xóa user
    modify <username> [full_name] [email]  - Sửa thông tin user
    list                                   - Liệt kê tất cả user
    search <pattern>                       - Tìm kiếm user
    show <username>                        - Hiển thị chi tiết user
    resetpw <username>                     - Đặt lại mật khẩu
    lock <username>                        - Khóa tài khoản
    unlock <username>                      - Mở khóa tài khoản
    expire <username> [days]               - Đặt hạn sử dụng
  
    {Colors.CYAN}Quản lý nhóm:{Colors.RESET}
    group-add <name> [description]         - Thêm nhóm mới
    group-delete <name>                    - Xóa nhóm
    group-list                             - Liệt kê tất cả nhóm
    group-show <name>                      - Hiển thị chi tiết nhóm
    group-add-user <username> <group>      - Thêm user vào nhóm
    group-remove-user <username> <group>   - Xóa user khỏi nhóm

  {Colors.CYAN}Phân quyền:{Colors.RESET}
    perm-add <username> <permission>       - Thêm quyền cho user
    perm-remove <username> <permission>    - Xóa quyền của user
    perm-list <username>                   - Liệt kê quyền của user

  {Colors.CYAN}Import/Export:{Colors.RESET}
    import <file>                          - Import user từ file
    export [file]                          - Export user ra file

  {Colors.CYAN}Khác:{Colors.RESET}
    logs [limit]                           - Xem log hoạt động
    logs-clear                             - Xóa log
    help                                   - Hiển thị trợ giúp này
    exit, quit, q                          - Thoát chương trình
                """)
            
            elif command == 'add':
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu username!{Colors.RESET}")
                    continue
                username = args[0]
                full_name = args[1] if len(args) > 1 else username
                email = args[2] if len(args) > 2 else f"{username}@localhost"
                manager.add_user(username, full_name, email)
            
            elif command == 'delete':
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu username!{Colors.RESET}")
                    continue
                manager.delete_user(args[0])
            
            elif command == 'modify':
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu username!{Colors.RESET}")
                    continue
                username = args[0]
                full_name = args[1] if len(args) > 1 else None
                email = args[2] if len(args) > 2 else None
                manager.modify_user(username, full_name, email)
            
            elif command == 'list':
                manager.display_users()
            
            elif command == 'search':
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu pattern tìm kiếm!{Colors.RESET}")
                    continue
                results = manager.search_users(args[0])
                if results:
                    manager.display_users(results)
                else:
                    print(f"{Colors.YELLOW}📭 Không tìm thấy user nào.{Colors.RESET}")
            
            elif command == 'show':
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu username!{Colors.RESET}")
                    continue
                manager.display_user_detail(args[0])
            
            elif command in ['resetpw', 'reset-password']:
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu username!{Colors.RESET}")
                    continue
                manager.reset_password(args[0])
            
            elif command == 'lock':
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu username!{Colors.RESET}")
                    continue
                manager.lock_user(args[0])
            
            elif command == 'unlock':
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu username!{Colors.RESET}")
                    continue
                manager.unlock_user(args[0])
            
            elif command == 'expire':
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu username!{Colors.RESET}")
                    continue
                username = args[0]
                days = int(args[1]) if len(args) > 1 else 30
                manager.expire_user(username, days)
            
            elif command in ['group-add', 'group-add']:
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu tên nhóm!{Colors.RESET}")
                    continue
                name = args[0]
                description = ' '.join(args[1:]) if len(args) > 1 else ''
                manager.add_group(name, description)
            
            elif command in ['group-delete', 'group-delete']:
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu tên nhóm!{Colors.RESET}")
                    continue
                manager.delete_group(args[0])
            
            elif command in ['group-list', 'group-list']:
                manager.display_groups()
            
            elif command in ['group-show', 'group-show']:
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu tên nhóm!{Colors.RESET}")
                    continue
                group = manager.show_group(args[0])
                if group:
                    print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
                    print(f"{Colors.BOLD}{Colors.CYAN} THÔNG TIN NHÓM{Colors.RESET}")
                    print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
                    print(f"{Colors.BOLD}Name:{Colors.RESET} {group.name}")
                    print(f"{Colors.BOLD}Description:{Colors.RESET} {group.description}")
                    print(f"{Colors.BOLD}Members:{Colors.RESET} {', '.join(group.members) if group.members else '-'}")
                    print(f"{Colors.BOLD}Permissions:{Colors.RESET} {', '.join(group.permissions) if group.permissions else '-'}")
                    print(f"{Colors.BOLD}Created:{Colors.RESET} {group.created_at}")
                    print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")
                else:
                    print(f"{Colors.RED}❌ Nhóm '{args[0]}' không tồn tại!{Colors.RESET}")
            
            elif command in ['group-add-user', 'group-add-user']:
                if len(args) < 2:
                    print(f"{Colors.RED}❌ Thiếu tham số! Cú pháp: group-add-user <username> <group>{Colors.RESET}")
                    continue
                manager.add_user_to_group(args[0], args[1])
            
            elif command in ['group-remove-user', 'group-remove-user']:
                if len(args) < 2:
                    print(f"{Colors.RED}❌ Thiếu tham số! Cú pháp: group-remove-user <username> <group>{Colors.RESET}")
                    continue
                manager.remove_user_from_group(args[0], args[1])
            
            elif command in ['perm-add', 'permission-add']:
                if len(args) < 2:
                    print(f"{Colors.RED}❌ Thiếu tham số! Cú pháp: perm-add <username> <permission>{Colors.RESET}")
                    continue
                manager.add_permission(args[0], args[1])
            
            elif command in ['perm-remove', 'permission-remove']:
                if len(args) < 2:
                    print(f"{Colors.RED}❌ Thiếu tham số! Cú pháp: perm-remove <username> <permission>{Colors.RESET}")
                    continue
                manager.remove_permission(args[0], args[1])
            
            elif command in ['perm-list', 'permission-list']:
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu username!{Colors.RESET}")
                    continue
                perms = manager.list_permissions(args[0])
                if perms:
                    print(f"{Colors.GREEN}📋 Quyền của user '{args[0]}':{Colors.RESET}")
                    for perm in perms:
                        print(f"  - {perm}")
                else:
                    print(f"{Colors.YELLOW}📭 User '{args[0]}' không có quyền nào.{Colors.RESET}")
            
            elif command == 'import':
                if len(args) < 1:
                    print(f"{Colors.RED}❌ Thiếu đường dẫn file!{Colors.RESET}")
                    continue
                if not os.path.exists(args[0]):
                    print(f"{Colors.RED}❌ File '{args[0]}' không tồn tại!{Colors.RESET}")
                    continue
                manager.import_users(args[0])
            
            elif command == 'export':
                file_path = args[0] if args else None
                manager.export_users(file_path)
            
            elif command == 'logs':
                limit = int(args[0]) if args else 20
                manager.display_logs(limit)
            
            elif command in ['logs-clear', 'logs-clear']:
                manager.logs = []
                manager.save_data()
                print(f"{Colors.GREEN}✅ Đã xóa toàn bộ log!{Colors.RESET}")
            
            elif command == 'stats':
                # Hiển thị thống kê
                total_users = len(manager.users)
                active_users = len([u for u in manager.users.values() if u.is_active and not u.is_locked])
                locked_users = len([u for u in manager.users.values() if u.is_locked])
                total_groups = len(manager.groups)
                
                print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
                print(f"{Colors.BOLD}{Colors.CYAN} THỐNG KÊ HỆ THỐNG{Colors.RESET}")
                print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
                print(f"{Colors.BOLD}Total Users:{Colors.RESET} {total_users}")
                print(f"{Colors.BOLD}Active Users:{Colors.RESET} {active_users}")
                print(f"{Colors.BOLD}Locked Users:{Colors.RESET} {locked_users}")
                print(f"{Colors.BOLD}Total Groups:{Colors.RESET} {total_groups}")
                print(f"{Colors.BOLD}Total Logs:{Colors.RESET} {len(manager.logs)}")
                print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")
            
            else:
                print(f"{Colors.RED}❌ Lệnh không hợp lệ! Nhập 'help' để xem danh sách lệnh.{Colors.RESET}")
                
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}👋 Tạm biệt!{Colors.RESET}")
            break
        except Exception as e:
            print(f"{Colors.RED}❌ Lỗi: {e}{Colors.RESET}")

def main():
    """Hàm chính"""
    parser = argparse.ArgumentParser(
        description="User Management Tool - Quản lý người dùng toàn diện",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ví dụ:
  # Chế độ tương tác
  python user_manager.py
  
  # Thêm user mới
  python user_manager.py --add john "John Doe" john@example.com
  
  # Liệt kê user
  python user_manager.py --list
  
  # Tìm kiếm user
  python user_manager.py --search john
  
  # Xóa user
  python user_manager.py --delete john
  
  # Thêm nhóm
  python user_manager.py --group-add developers "Development Team"
  
  # Import/Export
  python user_manager.py --import users.csv
  python user_manager.py --export users_backup.json
        """
    )
    
    parser.add_argument('-v', '--version', action='version', version=f'User Management Tool v{VERSION}')
    
    # User management
    parser.add_argument('--add', nargs='*', metavar='USER', help='Thêm user mới')
    parser.add_argument('--delete', metavar='USER', help='Xóa user')
    parser.add_argument('--modify', nargs='+', metavar='USER', help='Sửa thông tin user')
    parser.add_argument('--list', action='store_true', help='Liệt kê tất cả user')
    parser.add_argument('--search', metavar='PATTERN', help='Tìm kiếm user')
    parser.add_argument('--show', metavar='USER', help='Hiển thị chi tiết user')
    parser.add_argument('--reset-password', metavar='USER', help='Đặt lại mật khẩu')
    parser.add_argument('--lock', metavar='USER', help='Khóa tài khoản')
    parser.add_argument('--unlock', metavar='USER', help='Mở khóa tài khoản')
    parser.add_argument('--expire', nargs=2, metavar=('USER', 'DAYS'), help='Đặt hạn sử dụng')
    
    # Group management
    parser.add_argument('--group-add', nargs='+', metavar='GROUP', help='Thêm nhóm mới')
    parser.add_argument('--group-delete', metavar='GROUP', help='Xóa nhóm')
    parser.add_argument('--group-list', action='store_true', help='Liệt kê tất cả nhóm')
    parser.add_argument('--group-show', metavar='GROUP', help='Hiển thị chi tiết nhóm')
    parser.add_argument('--add-user-to-group', nargs=2, metavar=('USER', 'GROUP'), help='Thêm user vào nhóm')
    parser.add_argument('--remove-user-from-group', nargs=2, metavar=('USER', 'GROUP'), help='Xóa user khỏi nhóm')
    
    # Permission management
    parser.add_argument('--perm-add', nargs=2, metavar=('USER', 'PERM'), help='Thêm quyền cho user')
    parser.add_argument('--perm-remove', nargs=2, metavar=('USER', 'PERM'), help='Xóa quyền của user')
    parser.add_argument('--perm-list', metavar='USER', help='Liệt kê quyền của user')
    
    # Import/Export
    parser.add_argument('--import', dest='import_file', metavar='FILE', help='Import user từ file')
    parser.add_argument('--export', nargs='?', const='auto', metavar='FILE', help='Export user ra file')
    
    # Logs
    parser.add_argument('--logs', nargs='?', const=20, type=int, metavar='LIMIT', help='Xem log hoạt động')
    parser.add_argument('--logs-clear', action='store_true', help='Xóa log')
    
    # Stats
    parser.add_argument('--stats', action='store_true', help='Hiển thị thống kê')
    
    args = parser.parse_args()
    
    # Nếu không có tham số nào, chạy chế độ tương tác
    if len(sys.argv) == 1:
        interactive_mode()
        return
    
    manager = UserManager()
    
    # Xử lý các lệnh
    try:
        # User management
        if args.add is not None:
            username = args.add[0] if args.add else None
            full_name = args.add[1] if len(args.add) > 1 else username
            email = args.add[2] if len(args.add) > 2 else f"{username}@localhost"
            if username:
                manager.add_user(username, full_name, email)
        
        if args.delete:
            manager.delete_user(args.delete)
        
        if args.modify:
            username = args.modify[0]
            full_name = args.modify[1] if len(args.modify) > 1 else None
            email = args.modify[2] if len(args.modify) > 2 else None
            manager.modify_user(username, full_name, email)
        
        if args.list:
            manager.display_users()
        
        if args.search:
            results = manager.search_users(args.search)
            manager.display_users(results) if results else print(f"{Colors.YELLOW}📭 Không tìm thấy user nào.{Colors.RESET}")
        
        if args.show:
            manager.display_user_detail(args.show)
        
        if args.reset_password:
            manager.reset_password(args.reset_password)
        
        if args.lock:
            manager.lock_user(args.lock)
        
        if args.unlock:
            manager.unlock_user(args.unlock)
        
        if args.expire:
            manager.expire_user(args.expire[0], int(args.expire[1]))
        
        # Group management
        if args.group_add is not None:
            name = args.group_add[0]
            description = ' '.join(args.group_add[1:]) if len(args.group_add) > 1 else ''
            manager.add_group(name, description)
        
        if args.group_delete:
            manager.delete_group(args.group_delete)
        
        if args.group_list:
            manager.display_groups()
        
        if args.group_show:
            group = manager.show_group(args.group_show)
            if group:
                print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
                print(f"{Colors.BOLD}{Colors.CYAN} THÔNG TIN NHÓM{Colors.RESET}")
                print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
                print(f"{Colors.BOLD}Name:{Colors.RESET} {group.name}")
                print(f"{Colors.BOLD}Description:{Colors.RESET} {group.description}")
                print(f"{Colors.BOLD}Members:{Colors.RESET} {', '.join(group.members) if group.members else '-'}")
                print(f"{Colors.BOLD}Permissions:{Colors.RESET} {', '.join(group.permissions) if group.permissions else '-'}")
                print(f"{Colors.BOLD}Created:{Colors.RESET} {group.created_at}")
                print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")
            else:
                print(f"{Colors.RED}❌ Nhóm '{args.group_show}' không tồn tại!{Colors.RESET}")
        
        if args.add_user_to_group:
            manager.add_user_to_group(args.add_user_to_group[0], args.add_user_to_group[1])
        
        if args.remove_user_from_group:
            manager.remove_user_from_group(args.remove_user_from_group[0], args.remove_user_from_group[1])
        
        # Permission management
        if args.perm_add:
            manager.add_permission(args.perm_add[0], args.perm_add[1])
        
        if args.perm_remove:
            manager.remove_permission(args.perm_remove[0], args.perm_remove[1])
        
        if args.perm_list:
            perms = manager.list_permissions(args.perm_list)
            if perms:
                print(f"{Colors.GREEN}📋 Quyền của user '{args.perm_list}':{Colors.RESET}")
                for perm in perms:
                    print(f"  - {perm}")
            else:
                print(f"{Colors.YELLOW}📭 User '{args.perm_list}' không có quyền nào.{Colors.RESET}")
        
        # Import/Export
        if args.import_file:
            if os.path.exists(args.import_file):
                manager.import_users(args.import_file)
            else:
                print(f"{Colors.RED}❌ File '{args.import_file}' không tồn tại!{Colors.RESET}")
        
        if args.export:
            if args.export == 'auto':
                manager.export_users()
            else:
                manager.export_users(args.export)
        
        # Logs
        if args.logs is not None:
            manager.display_logs(args.logs)
        
        if args.logs_clear:
            manager.logs = []
            manager.save_data()
            print(f"{Colors.GREEN}✅ Đã xóa toàn bộ log!{Colors.RESET}")
        
        # Stats
        if args.stats:
            total_users = len(manager.users)
            active_users = len([u for u in manager.users.values() if u.is_active and not u.is_locked])
            locked_users = len([u for u in manager.users.values() if u.is_locked])
            total_groups = len(manager.groups)
            
            print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
            print(f"{Colors.BOLD}{Colors.CYAN} THỐNG KÊ HỆ THỐNG{Colors.RESET}")
            print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
            print(f"{Colors.BOLD}Total Users:{Colors.RESET} {total_users}")
            print(f"{Colors.BOLD}Active Users:{Colors.RESET} {active_users}")
            print(f"{Colors.BOLD}Locked Users:{Colors.RESET} {locked_users}")
            print(f"{Colors.BOLD}Total Groups:{Colors.RESET} {total_groups}")
            print(f"{Colors.BOLD}Total Logs:{Colors.RESET} {len(manager.logs)}")
            print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")
            
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}⏹️ Đã hủy bỏ.{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"{Colors.RED}❌ Lỗi: {e}{Colors.RESET}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
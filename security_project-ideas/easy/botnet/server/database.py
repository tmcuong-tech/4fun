#!/usr/bin/env python3
"""
Database Module
Quản lý database cho botnet
"""

import sqlite3
import json
import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional
from contextlib import contextmanager

from .config import ServerConfig

class Database:
    """Quản lý database SQLite"""
    
    def __init__(self):
        self.db_path = ServerConfig.get_db_path()
        self._init_db()
    
    @contextmanager
    def get_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()
    
    def _init_db(self):
        """Initialize database tables"""
        with self.get_connection() as conn:
            # Bots table
            conn.execute("""
                CREATE TABLE IF NOT EXISTS bots (
                    id TEXT PRIMARY KEY,
                    hostname TEXT,
                    ip TEXT,
                    os TEXT,
                    version TEXT,
                    status TEXT DEFAULT 'active',
                    last_seen TIMESTAMP,
                    connected_at TIMESTAMP,
                    metadata TEXT,
                    tasks TEXT
                )
            """)
            
            # Commands table
            conn.execute("""
                CREATE TABLE IF NOT EXISTS commands (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    bot_id TEXT,
                    command TEXT,
                    params TEXT,
                    status TEXT DEFAULT 'pending',
                    result TEXT,
                    created_at TIMESTAMP,
                    executed_at TIMESTAMP,
                    FOREIGN KEY (bot_id) REFERENCES bots (id)
                )
            """)
            
            # Logs table
            conn.execute("""
                CREATE TABLE IF NOT EXISTS logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    bot_id TEXT,
                    level TEXT,
                    message TEXT,
                    timestamp TIMESTAMP,
                    FOREIGN KEY (bot_id) REFERENCES bots (id)
                )
            """)
            
            # Create indexes
            conn.execute("CREATE INDEX IF NOT EXISTS idx_bots_status ON bots(status)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_commands_status ON commands(status)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_logs_timestamp ON logs(timestamp)")
    
    # ============================================================
    # BOT OPERATIONS
    # ============================================================
    
    def add_bot(self, bot_id: str, hostname: str, ip: str, 
                os_info: str, version: str, metadata: Dict = None) -> bool:
        """Add or update bot"""
        try:
            with self.get_connection() as conn:
                conn.execute("""
                    INSERT OR REPLACE INTO bots 
                    (id, hostname, ip, os, version, status, last_seen, connected_at, metadata)
                    VALUES (?, ?, ?, ?, ?, 'active', ?, ?, ?)
                """, (
                    bot_id, hostname, ip, os_info, version,
                    datetime.datetime.now().isoformat(),
                    datetime.datetime.now().isoformat(),
                    json.dumps(metadata or {})
                ))
                return True
        except Exception as e:
            print(f"Database error: {e}")
            return False
    
    def update_bot_status(self, bot_id: str, status: str) -> bool:
        """Update bot status"""
        try:
            with self.get_connection() as conn:
                conn.execute("""
                    UPDATE bots 
                    SET status = ?, last_seen = ?
                    WHERE id = ?
                """, (status, datetime.datetime.now().isoformat(), bot_id))
                return True
        except Exception:
            return False
    
    def get_bot(self, bot_id: str) -> Optional[Dict]:
        """Get bot by ID"""
        try:
            with self.get_connection() as conn:
                cursor = conn.execute("SELECT * FROM bots WHERE id = ?", (bot_id,))
                row = cursor.fetchone()
                if row:
                    return dict(row)
                return None
        except Exception:
            return None
    
    def get_all_bots(self, status: str = None) -> List[Dict]:
        """Get all bots"""
        try:
            with self.get_connection() as conn:
                query = "SELECT * FROM bots"
                params = []
                if status:
                    query += " WHERE status = ?"
                    params.append(status)
                query += " ORDER BY last_seen DESC"
                
                cursor = conn.execute(query, params)
                return [dict(row) for row in cursor.fetchall()]
        except Exception:
            return []
    
    def get_active_bots(self) -> List[Dict]:
        """Get active bots"""
        return self.get_all_bots(status="active")
    
    def delete_bot(self, bot_id: str) -> bool:
        """Delete bot"""
        try:
            with self.get_connection() as conn:
                conn.execute("DELETE FROM bots WHERE id = ?", (bot_id,))
                conn.execute("DELETE FROM commands WHERE bot_id = ?", (bot_id,))
                return True
        except Exception:
            return False
    
    # ============================================================
    # COMMAND OPERATIONS
    # ============================================================
    
    def add_command(self, bot_id: str, command: str, params: Dict = None) -> bool:
        """Add command for bot"""
        try:
            with self.get_connection() as conn:
                conn.execute("""
                    INSERT INTO commands (bot_id, command, params, status, created_at)
                    VALUES (?, ?, ?, 'pending', ?)
                """, (
                    bot_id, command, json.dumps(params or {}),
                    datetime.datetime.now().isoformat()
                ))
                return True
        except Exception:
            return False
    
    def get_pending_commands(self, bot_id: str) -> List[Dict]:
        """Get pending commands for bot"""
        try:
            with self.get_connection() as conn:
                cursor = conn.execute("""
                    SELECT * FROM commands 
                    WHERE bot_id = ? AND status = 'pending'
                    ORDER BY created_at ASC
                """, (bot_id,))
                return [dict(row) for row in cursor.fetchall()]
        except Exception:
            return []
    
    def update_command_status(self, cmd_id: int, status: str, result: str = None) -> bool:
        """Update command status"""
        try:
            with self.get_connection() as conn:
                conn.execute("""
                    UPDATE commands 
                    SET status = ?, result = ?, executed_at = ?
                    WHERE id = ?
                """, (status, result, datetime.datetime.now().isoformat(), cmd_id))
                return True
        except Exception:
            return False
    
    def get_command_history(self, bot_id: str, limit: int = 50) -> List[Dict]:
        """Get command history for bot"""
        try:
            with self.get_connection() as conn:
                cursor = conn.execute("""
                    SELECT * FROM commands 
                    WHERE bot_id = ?
                    ORDER BY created_at DESC
                    LIMIT ?
                """, (bot_id, limit))
                return [dict(row) for row in cursor.fetchall()]
        except Exception:
            return []
    
    # ============================================================
    # LOG OPERATIONS
    # ============================================================
    
    def add_log(self, bot_id: str, level: str, message: str) -> bool:
        """Add log entry"""
        try:
            with self.get_connection() as conn:
                conn.execute("""
                    INSERT INTO logs (bot_id, level, message, timestamp)
                    VALUES (?, ?, ?, ?)
                """, (bot_id, level, message, datetime.datetime.now().isoformat()))
                return True
        except Exception:
            return False
    
    def get_logs(self, limit: int = 100, bot_id: str = None) -> List[Dict]:
        """Get logs"""
        try:
            with self.get_connection() as conn:
                query = "SELECT * FROM logs"
                params = []
                if bot_id:
                    query += " WHERE bot_id = ?"
                    params.append(bot_id)
                query += " ORDER BY timestamp DESC LIMIT ?"
                params.append(limit)
                
                cursor = conn.execute(query, params)
                return [dict(row) for row in cursor.fetchall()]
        except Exception:
            return []
    
    def get_stats(self) -> Dict:
        """Get database statistics"""
        try:
            with self.get_connection() as conn:
                stats = {}
                
                cursor = conn.execute("SELECT COUNT(*) FROM bots")
                stats['total_bots'] = cursor.fetchone()[0]
                
                cursor = conn.execute("SELECT COUNT(*) FROM bots WHERE status = 'active'")
                stats['active_bots'] = cursor.fetchone()[0]
                
                cursor = conn.execute("SELECT COUNT(*) FROM commands")
                stats['total_commands'] = cursor.fetchone()[0]
                
                cursor = conn.execute("SELECT COUNT(*) FROM commands WHERE status = 'pending'")
                stats['pending_commands'] = cursor.fetchone()[0]
                
                return stats
        except Exception:
            return {}
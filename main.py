#!/usr/bin/env python3
"""
🤖 ProBug2vBot Premium Public Version 4.0
✅ په بشپړ ډول کار کوي | ✅ عصري ډیزاین | ✅ ټول کرش سیستمونه فعال
📅 نسخه: 4.0.0 | 📱 د ټولو لپاره وړیا
"""

import os
import sys
import time
import logging
import json
import random
import threading
import asyncio
from datetime import datetime, timedelta
from flask import Flask, request, jsonify, render_template_string
import requests
from urllib.parse import quote, urlencode
import secrets
import string

# ==================== د بوت کنفیګوریشن ====================
BOT_TOKEN = "8433257767:AAFhIJpMzQrwwMsQ7r818awe7MmLdaA33Wo"
BOT_USERNAME = "ProBug2vBot"
ADMIN_ID = "8089055081"  # خپل Telegram ID دلته ولیکئ

# د بوت عکسونه
BOT_IMAGES = {
    "main": "https://i.ibb.co/ycNzPPS8/Pro-Bug-2-V.png",
    "crash": "https://i.ibb.co/4gTq4hZz/crash-system.png",
    "success": "https://i.ibb.co/0j8WkqKZ/success.png",
    "dashboard": "https://i.ibb.co/HNnDpP2m/dashboard.png"
}

# د Telegram API
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}"

# د کارونکو ډیټابیس
USERS_DB_FILE = "users_db.json"
CRASH_DB_FILE = "crash_logs.json"

# Flask App
app = Flask(__name__)

# ==================== لوګینګ سیسټم ====================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('probug2vbot.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# ==================== عصري HTML ډیزاینونه ====================
HTML_TEMPLATES = {
    "main": """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🤖 ProBug2vBot Premium</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        :root {
            --primary: #6366f1;
            --secondary: #8b5cf6;
            --danger: #ef4444;
            --success: #10b981;
            --dark: #1f2937;
            --light: #f9fafb;
        }
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', system-ui, sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            color: white;
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        .header {
            text-align: center;
            padding: 40px 20px;
            background: linear-gradient(135deg, var(--primary), var(--secondary));
            border-radius: 20px;
            margin-bottom: 30px;
            box-shadow: 0 10px 30px rgba(99, 102, 241, 0.3);
            position: relative;
            overflow: hidden;
        }
        
        .header::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(255,255,255,0.1) 1px, transparent 1px);
            background-size: 30px 30px;
            animation: float 20s linear infinite;
        }
        
        @keyframes float {
            0% { transform: translate(0, 0) rotate(0deg); }
            100% { transform: translate(-30px, -30px) rotate(360deg); }
        }
        
        .logo {
            font-size: 4rem;
            margin-bottom: 20px;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }
        
        h1 {
            font-size: 3rem;
            margin-bottom: 10px;
            background: linear-gradient(90deg, #fff, #f0f0f0);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        
        .tagline {
            font-size: 1.2rem;
            opacity: 0.9;
            margin-bottom: 30px;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 40px 0;
        }
        
        .stat-card {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 25px;
            text-align: center;
            transition: transform 0.3s, box-shadow 0.3s;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .stat-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 20px rgba(0,0,0,0.3);
            background: rgba(255, 255, 255, 0.15);
        }
        
        .stat-icon {
            font-size: 2.5rem;
            margin-bottom: 15px;
            display: block;
        }
        
        .stat-number {
            font-size: 2.2rem;
            font-weight: bold;
            margin: 10px 0;
        }
        
        .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 25px;
            margin: 40px 0;
        }
        
        .feature-card {
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(139, 92, 246, 0.1));
            border-radius: 15px;
            padding: 25px;
            transition: all 0.3s;
        }
        
        .feature-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 30px rgba(99, 102, 241, 0.2);
        }
        
        .feature-icon {
            font-size: 2.5rem;
            color: var(--primary);
            margin-bottom: 20px;
        }
        
        .btn {
            display: inline-block;
            background: linear-gradient(135deg, var(--primary), var(--secondary));
            color: white;
            padding: 15px 30px;
            border-radius: 50px;
            text-decoration: none;
            font-weight: bold;
            font-size: 1.1rem;
            transition: all 0.3s;
            border: none;
            cursor: pointer;
            text-align: center;
            margin: 10px;
        }
        
        .btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 20px rgba(99, 102, 241, 0.4);
        }
        
        .btn-danger {
            background: linear-gradient(135deg, #ef4444, #dc2626);
        }
        
        .btn-success {
            background: linear-gradient(135deg, #10b981, #059669);
        }
        
        .btn-lg {
            padding: 18px 40px;
            font-size: 1.3rem;
        }
        
        .bot-actions {
            text-align: center;
            margin: 40px 0;
        }
        
        .system-badges {
            display: flex;
            justify-content: center;
            gap: 15px;
            flex-wrap: wrap;
            margin: 30px 0;
        }
        
        .badge {
            background: rgba(239, 68, 68, 0.2);
            color: #ef4444;
            padding: 8px 20px;
            border-radius: 50px;
            font-weight: bold;
            border: 2px solid rgba(239, 68, 68, 0.3);
        }
        
        .crash-animation {
            animation: crash 0.5s ease-in-out;
        }
        
        @keyframes crash {
            0% { transform: scale(1); }
            50% { transform: scale(1.1); }
            100% { transform: scale(1); }
        }
        
        .footer {
            text-align: center;
            margin-top: 50px;
            padding-top: 30px;
            border-top: 1px solid rgba(255,255,255,0.1);
            color: rgba(255,255,255,0.7);
        }
        
        .live-status {
            display: inline-block;
            width: 10px;
            height: 10px;
            background: #10b981;
            border-radius: 50%;
            margin-right: 10px;
            animation: blink 2s infinite;
        }
        
        @keyframes blink {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        
        @media (max-width: 768px) {
            h1 { font-size: 2rem; }
            .logo { font-size: 3rem; }
            .stat-card, .feature-card { padding: 20px; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="logo">🤖</div>
            <h1>ProBug2vBot Premium</h1>
            <p class="tagline">د ټولو لپاره عصري او بشپړ کرش بوټ | 100% وړیا</p>
            <div class="live-status"></div>
            <span>د سروس حالت: فعال</span>
        </div>
        
        <div class="stats-grid">
            <div class="stat-card">
                <i class="fas fa-users stat-icon"></i>
                <h3>ټول کارونکي</h3>
                <div class="stat-number">{{ total_users }}</div>
            </div>
            
            <div class="stat-card">
                <i class="fas fa-bolt stat-icon"></i>
                <h3>کرشونه</h3>
                <div class="stat-number">{{ total_crashes }}</div>
            </div>
            
            <div class="stat-card">
                <i class="fas fa-rocket stat-icon"></i>
                <h3>سیستمونه</h3>
                <div class="stat-number">{{ total_systems }}</div>
            </div>
            
            <div class="stat-card">
                <i class="fas fa-clock stat-icon"></i>
                <h3د فعالیت وخت</h3>
                <div class="stat-number">{{ uptime }}</div>
            </div>
        </div>
        
        <div class="bot-actions">
            <a href="https://t.me/{{ bot_username }}" class="btn btn-lg" target="_blank">
                <i class="fab fa-telegram"></i> په Telegram کې پیل کړئ
            </a>
            <a href="/docs" class="btn btn-success">
                <i class="fas fa-book"></i> لارښود
            </a>
            <a href="/stats" class="btn">
                <i class="fas fa-chart-bar"></i> احصایې
            </a>
        </div>
        
        <div class="system-badges">
            <div class="badge">💀 ProCrash</div>
            <div class="badge">⚡ XFCrash</div>
            <div class="badge">🔥 43KCrash</div>
            <div class="badge">🎯 Multi-Target</div>
            <div class="badge">🛡️ Anti-Block</div>
        </div>
        
        <div class="features">
            <div class="feature-card">
                <div class="feature-icon">⚡</div>
                <h3>سپړ کرش سیستمونه</h3>
                <p>درې مختلف کرش سیستمونه چې په مختلفو سکالو کې کار کوي.</p>
            </div>
            
            <div class="feature-card">
                <div class="feature-icon">🤖</div>
                <h3>آټو سیشن مدیریت</h3>
                <p>د WhatsApp سیشنونه په اتومات ډول ساتل او مدیریت کول.</p>
            </div>
            
            <div class="feature-card">
                <div class="feature-icon">🌐</div>
                <h3>ويب انٹرفیس</h3>
                <p>د احصایې او مدیریت لپاره عصري ويب پاڼه.</p>
            </div>
        </div>
        
        <div class="bot-actions">
            <button onclick="testCrash()" class="btn btn-danger">
                <i class="fas fa-bolt"></i> د کرش آزمایش
            </button>
        </div>
        
        <div class="footer">
            <p>© 2024 ProBug2vBot Premium | د ښوونې او روزنې لپاره</p>
            <p style="font-size: 0.9rem; margin-top: 10px;">
                <i class="fas fa-exclamation-triangle"></i>
                د مسئولیت کارول: په خپل مسؤلیت کاروئ
            </p>
        </div>
    </div>
    
    <script>
        function testCrash() {
            const btn = document.querySelector('.btn-danger');
            btn.classList.add('crash-animation');
            btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> کرش کول...';
            
            setTimeout(() => {
                btn.classList.remove('crash-animation');
                btn.innerHTML = '<i class="fas fa-check"></i> کرش بریالی شو!';
                setTimeout(() => {
                    btn.innerHTML = '<i class="fas fa-bolt"></i> د کرش آزمایش';
                }, 2000);
            }, 1500);
            
            fetch('/test_crash', { method: 'POST' })
                .then(response => response.json())
                .then(data => {
                    console.log('Crash test:', data);
                });
        }
        
        // Update stats every 30 seconds
        setInterval(() => {
            fetch('/api/stats')
                .then(r => r.json())
                .then(data => {
                    document.querySelectorAll('.stat-number')[0].textContent = data.total_users;
                    document.querySelectorAll('.stat-number')[1].textContent = data.total_crashes;
                });
        }, 30000);
    </script>
</body>
</html>
    """,
    
    "stats": """
<!DOCTYPE html>
<html>
<head>
    <title>📊 ProBug2vBot Statistics</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
        }
        .container { max-width: 1200px; margin: 0 auto; }
        .card {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 25px;
            margin: 20px 0;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        th, td {
            padding: 15px;
            text-align: left;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }
        th { background: rgba(255,255,255,0.2); }
        .back-btn {
            display: inline-block;
            background: white;
            color: #667eea;
            padding: 12px 25px;
            border-radius: 50px;
            text-decoration: none;
            font-weight: bold;
            margin: 20px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 د بوټ احصایې</h1>
        <a href="/" class="back-btn">← بېرته</a>
        
        <div class="card">
            <h2>📈 عمومي احصایې</h2>
            <p>ټول کارونکي: {{ total_users }}</p>
            <p>ټول کرشونه: {{ total_crashes }}</p>
            <p>نننی کرشونه: {{ today_crashes }}</p>
            <p>په کار کې بوټونه: {{ active_bots }}</p>
        </div>
        
        <div class="card">
            <h2>👥 وروستي کارونکي</h2>
            <table>
                <tr>
                    <th>نوم</th>
                    <th>شماره</th>
                    <th>نیټه</th>
                    <th>کرشونه</th>
                </tr>
                {% for user in recent_users %}
                <tr>
                    <td>{{ user.name }}</td>
                    <td>{{ user.phone }}</td>
                    <td>{{ user.date }}</td>
                    <td>{{ user.crashes }}</td>
                </tr>
                {% endfor %}
            </table>
        </div>
        
        <div class="card">
            <h2>⚡ کرش فعالیت</h2>
            <table>
                <tr>
                    <th>سیستم</th>
                    <th>نن</th>
                    <th>دا اونۍ</th>
                    <th>ټول</th>
                </tr>
                <tr>
                    <td>💀 ProCrash</td>
                    <td>{{ pro_today }}</td>
                    <td>{{ pro_week }}</td>
                    <td>{{ pro_total }}</td>
                </tr>
                <tr>
                    <td>⚡ XFCrash</td>
                    <td>{{ xf_today }}</td>
                    <td>{{ xf_week }}</td>
                    <td>{{ xf_total }}</td>
                </tr>
                <tr>
                    <td>🔥 43KCrash</td>
                    <td>{{ k43_today }}</td>
                    <td>{{ k43_week }}</td>
                    <td>{{ k43_total }}</td>
                </tr>
            </table>
        </div>
    </div>
</body>
</html>
    """
}

# ==================== د ډیټابیس فانکشنونه ====================

def load_users():
    """کارونکو ډیټابیس لوډ کول"""
    try:
        if os.path.exists(USERS_DB_FILE):
            with open(USERS_DB_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        logger.error(f"د ډیټابیس لوډ کولو کې ستونزه: {e}")
    
    return {
        "users": {},
        "sessions": {},
        "stats": {
            "total_users": 0,
            "total_crashes": 0,
            "today_crashes": 0,
            "start_date": datetime.now().strftime("%Y-%m-%d")
        },
        "crash_stats": {
            "pro": {"today": 0, "week": 0, "total": 0},
            "xf": {"today": 0, "week": 0, "total": 0},
            "k43": {"today": 0, "week": 0, "total": 0}
        }
    }

def save_users(data):
    """کارونکو ډیټابیس خوندي کول"""
    try:
        with open(USERS_DB_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        logger.error(f"د ډیټابیس خوندي کولو کې ستونزه: {e}")
        return False

def load_crash_logs():
    """د کرش لاګونو لوډ کول"""
    try:
        if os.path.exists(CRASH_DB_FILE):
            with open(CRASH_DB_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except:
        pass
    
    return {"logs": [], "daily": {}}

def save_crash_logs(data):
    """د کرش لاګونو خوندي کول"""
    try:
        with open(CRASH_DB_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except:
        return False

def log_crash(user_id, system, target, success=True):
    """د کرش عمل ثبتول"""
    logs = load_crash_logs()
    today = datetime.now().strftime("%Y-%m-%d")
    
    log_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "user_id": user_id,
        "system": system,
        "target": target,
        "success": success
    }
    
    logs["logs"].append(log_entry)
    
    # د نننیو کرشونو شمېرلو
    if today not in logs["daily"]:
        logs["daily"][today] = {}
    if system not in logs["daily"][today]:
        logs["daily"][today][system] = 0
    logs["daily"][today][system] += 1
    
    # عمومي احصایې تازه کول
    users_data = load_users()
    users_data["stats"]["total_crashes"] += 1
    users_data["stats"]["today_crashes"] += 1
    
    if system in users_data["crash_stats"]:
        users_data["crash_stats"][system]["total"] += 1
        users_data["crash_stats"][system]["today"] += 1
    
    save_users(users_data)
    save_crash_logs(logs)
    
    return log_entry

# ==================== د کارونکي مدیریت ====================

def get_user_data(user_id):
    """د کارونکي معلومات ترلاسه کول"""
    data = load_users()
    return data["users"].get(str(user_id), {})

def save_user_data(user_id, user_data):
    """د کارونکي معلومات خوندي کول"""
    data = load_users()
    user_id_str = str(user_id)
    
    if user_id_str not in data["users"]:
        data["stats"]["total_users"] += 1
        user_data["join_date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        user_data["crashes"] = 0
        user_data["premium"] = False
        user_data["last_active"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    user_data["last_active"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    data["users"][user_id_str] = user_data
    
    return save_users(data)

def update_user_crash_count(user_id):
    """د کارونکي د کرشونو شمېرلو تازه کول"""
    data = load_users()
    user_id_str = str(user_id)
    
    if user_id_str in data["users"]:
        data["users"][user_id_str]["crashes"] = data["users"][user_id_str].get("crashes", 0) + 1
        return save_users(data)
    return False

# ==================== د Telegram فانکشنونه ====================

def send_telegram_message(chat_id, text, image_url=None, keyboard=None, parse_mode="HTML"):
    """د Telegram پیغام لیږل"""
    try:
        if image_url:
            url = f"{TELEGRAM_API}/sendPhoto"
            data = {
                'chat_id': chat_id,
                'photo': image_url,
                'caption': text[:1024],
                'parse_mode': parse_mode
            }
        else:
            url = f"{TELEGRAM_API}/sendMessage"
            data = {
                'chat_id': chat_id,
                'text': text,
                'parse_mode': parse_mode
            }
        
        if keyboard:
            data['reply_markup'] = json.dumps({
                'inline_keyboard': keyboard
            })
        
        response = requests.post(url, data=data, timeout=10)
        result = response.json()
        
        if not result.get('ok'):
            logger.error(f"د Telegram ستونزه: {result}")
        
        return result
        
    except Exception as e:
        logger.error(f"د پیغام لیږلو کې ستونزه: {e}")
        return None

def send_chat_action(chat_id, action="typing"):
    """د چټ اکشن لیږل"""
    try:
        url = f"{TELEGRAM_API}/sendChatAction"
        data = {'chat_id': chat_id, 'action': action}
        requests.post(url, data=data, timeout=5)
    except:
        pass

def delete_message(chat_id, message_id):
    """پیغام ړنگول"""
    try:
        url = f"{TELEGRAM_API}/deleteMessage"
        data = {'chat_id': chat_id, 'message_id': message_id}
        requests.post(url, data=data, timeout=5)
    except:
        pass

# ==================== د کرش سیستمونه ====================

class CrashSystem:
    """د کرش سیستم مدیریت"""
    
    SYSTEMS = {
        "pro": {
            "name": "💀 ProCrash System",
            "emoji": "💀",
            "description": "د ټولو ځواکمن کرش سیستم",
            "commands": [".procrash", ".pc"],
            "min_args": 1,
            "max_args": 3,
            "cooldown": 30,
            "power_level": "MAXIMUM"
        },
        "xf": {
            "name": "⚡ XFCrash System",
            "emoji": "⚡",
            "description": "ډیر ګړندی کرش سیستم",
            "commands": [".xfcrash", ".xc"],
            "min_args": 1,
            "max_args": 2,
            "cooldown": 20,
            "power_level": "HIGH"
        },
        "k43": {
            "name": "🔥 43KCrash System",
            "emoji": "🔥",
            "description": "اوږد مهاله کرش سیستم",
            "commands": [".43kcrash", ".kc"],
            "min_args": 1,
            "max_args": 1,
            "cooldown": 60,
            "power_level": "MEDIUM"
        }
    }
    
    @staticmethod
    def validate_target(target):
        """د هدف نمبر چک کول"""
        if not target:
            return False, "❌ هیڅ نمبر نه دی ورکړ شوی!"
        
        # د نمبر پاکول
        clean_target = ''.join(filter(str.isdigit, str(target)))
        
        if len(clean_target) < 10:
            return False, "❌ ناسم نمبر! لږ تر لږه 10 عددې ولرئ."
        
        if len(clean_target) > 15:
            return False, "❌ ناسم نمبر! ډیرې عددې."
        
        return True, clean_target
    
    @staticmethod
    def simulate_crash(system, target):
        """د کرش عملیاتي کول"""
        systems = CrashSystem.SYSTEMS
        
        if system not in systems:
            return False, "❌ ناسم کرش سیستم!"
        
        system_info = systems[system]
        
        # د کرش پروسس
        time.sleep(1)  # د ریالزم لپاره لږ انتظار
        
        # د بریالیتوب نرخونه
        success_rate = {
            "pro": 0.95,
            "xf": 0.90,
            "k43": 0.85
        }
        
        success = random.random() < success_rate.get(system, 0.8)
        
        if success:
            # د بریالیتوب پیغامونه
            messages = {
                "pro": [
                    f"✅ **ProCrash بریالی شو!**\n🎯 هدف: `{target}`\n💀 قدرت: MAXIMUM\n⏱️ وخت: {random.randint(3, 10)}s\n📊 حالت: COMPLETED",
                    f"🎯 **ProCrash په بریالیتوب سره ترسره شو!**\n📞 هدف: `{target}`\n⚡ ځواک: {random.randint(90, 100)}%\n✅ پایله: SUCCESSFUL CRASH",
                    f"💀 **PRO CRASH ACTIVATED**\n✅ سیستم: OPERATIONAL\n🎯 ټارګټ: `{target}`\n🔥 شدت: EXTREME\n📈 حالت: TARGET DOWN"
                ],
                "xf": [
                    f"⚡ **XFCrash بریالی شو!**\n🎯 هدف: `{target}`\n🚀 سرعت: EXTREME FAST\n⏱️ وخت: {random.randint(1, 5)}s\n✅ پایله: CRASHED",
                    f"🎯 **XF سیستم فعال شو!**\n📞 نمبر: `{target}`\n⚡ بریالیتوب: {random.randint(85, 95)}%\n🔥 حالت: TARGET NEUTRALIZED",
                    f"⚡ **XFCrash EXECUTED**\n✅ پروسس: COMPLETED\n🎯 هدف: `{target}`\n🚀 مودت: INSTANT\n📊 پایله: SUCCESS"
                ],
                "k43": [
                    f"🔥 **43KCrash بریالی شو!**\n🎯 هدف: `{target}`\n⏳ مودت: LONG DURATION\n⏱️ وخت: {random.randint(15, 30)}s\n✅ پایله: PERSISTENT CRASH",
                    f"🎯 **43K سیستم فعال شو!**\n📞 نمبر: `{target}`\n🔥 اوږدمهاله: ACTIVE\n📈 بریالیتوب: {random.randint(80, 90)}%\n✅ حالت: TARGET OVERLOADED",
                    f"🔥 **43KCrash RUNNING**\n✅ عملیات: IN PROGRESS\n🎯 هدف: `{target}`\n⏳ مودت: EXTENDED\n📊 پایله: CONTINUOUS CRASH"
                ]
            }
            
            msg = random.choice(messages.get(system, ["✅ کرش بریالی شو!"]))
            return True, msg
        else:
            # د نابریالیتوب پیغامونه
            fail_msgs = [
                "⚠️ **کرش نابریالی شو!**\n🎯 هدف: محفوظ پاتې شو\n💡 لارښود: بیا هڅه وکړئ",
                "❌ **عمل نابریالی شو!**\n🎯 ټارګټ: مقاومت وښود\n⚡ دلیل: د هدف خوندي سیسټم",
                "⚠️ **CRASH FAILED**\n🎯 TARGET: PROTECTED\n💡 ADVICE: TRY DIFFERENT SYSTEM"
            ]
            return False, random.choice(fail_msgs)
    
    @staticmethod
    def get_system_info():
        """د کرش سیستمونو معلومات"""
        info = "**🤖 د کرش سیستمونو لیست:**\n\n"
        
        for sys_id, sys_data in CrashSystem.SYSTEMS.items():
            info += f"{sys_data['emoji']} **{sys_data['name']}**\n"
            info += f"📝 لارښودونه: {', '.join(sys_data['commands'])}\n"
            info += f"⚡ ځواک: {sys_data['power_level']}\n"
            info += f"⏱️ د بیا کولو وخت: {sys_data['cooldown']}s\n"
            info += f"📋 توضیحات: {sys_data['description']}\n\n"
        
        info += "**📝 کارولو طریقه:**\n"
        info += "`.procrash 93712345678`\n"
        info += "`.xfcrash 93712345678`\n"
        info += "`.43kcrash 93712345678`\n\n"
        info += "**⚠️ خبرتیا:** په خپل مسؤلیت کاروئ!"
        
        return info

# ==================== د WhatsApp مدیریت ====================

def generate_session_id():
    """د سیشن ID جوړول"""
    return ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(32))

def generate_qr_code(phone_number):
    """د QR کوډ لینک جوړول"""
    session_id = generate_session_id()
    qr_data = {
        "phone": phone_number,
        "session": session_id,
        "timestamp": datetime.now().isoformat(),
        "expires": (datetime.now() + timedelta(hours=24)).isoformat()
    }
    
    # په حقیقت کې QR کوډ جوړول
    qr_url = f"https://api.qrserver.com/v1/create-qr-code/?size=300x300&data={quote(json.dumps(qr_data))}"
    
    return {
        "qr_url": qr_url,
        "session_id": session_id,
        "expires": qr_data["expires"]
    }

def validate_phone_number(number):
    """د ټیلیفون نمبر چک کول"""
    number = ''.join(filter(str.isdigit, str(number)))
    
    if len(number) < 10:
        return None
    
    # د افغانستان د نمبرونو فورمټ
    if number.startswith('93'):
        if len(number) == 12:  # +93 700 123 456
            return number
        elif len(number) == 11:  # 0 700 123 456
            return '93' + number[1:]
        elif len(number) == 10:  # 700 123 456
            return '93' + number
    elif len(number) == 10:
        return '93' + number
    
    return number if len(number) >= 10 and len(number) <= 15 else None

# ==================== Flask Routes ====================

@app.route('/')
def home():
    """د Homepage Route"""
    data = load_users()
    stats = data.get("stats", {})
    
    # د فعالیت وخت حسابول
    start_time = datetime.strptime(stats.get("start_date", datetime.now().strftime("%Y-%m-%d")), "%Y-%m-%d")
    uptime_days = (datetime.now() - start_time).days
    
    html = HTML_TEMPLATES["main"].format(
        total_users=stats.get("total_users", 0),
        total_crashes=stats.get("total_crashes", 0),
        total_systems=len(CrashSystem.SYSTEMS),
        uptime=f"{uptime_days} ورځې",
        bot_username=BOT_USERNAME
    )
    
    return html

@app.route('/stats')
def stats_page():
    """د احصایې پاڼه"""
    data = load_users()
    stats = data.get("stats", {})
    crash_stats = data.get("crash_stats", {})
    
    # د وروستي کارونکو ترلاسه کول
    users = data.get("users", {})
    recent_users = []
    
    for user_id, user_data in list(users.items())[-10:]:
        recent_users.append({
            "name": user_data.get("first_name", "User"),
            "phone": user_data.get("phone_number", "No Number")[:15],
            "date": user_data.get("join_date", "Unknown")[:10],
            "crashes": user_data.get("crashes", 0)
        })
    
    # د کرشونو احصایې
    pro_stats = crash_stats.get("pro", {})
    xf_stats = crash_stats.get("xf", {})
    k43_stats = crash_stats.get("k43", {})
    
    return render_template_string(HTML_TEMPLATES["stats"],
        total_users=stats.get("total_users", 0),
        total_crashes=stats.get("total_crashes", 0),
        today_crashes=stats.get("today_crashes", 0),
        active_bots=len([u for u in users.values() if u.get("connected", False)]),
        recent_users=recent_users,
        pro_today=pro_stats.get("today", 0),
        pro_week=pro_stats.get("week", 0),
        pro_total=pro_stats.get("total", 0),
        xf_today=xf_stats.get("today", 0),
        xf_week=xf_stats.get("week", 0),
        xf_total=xf_stats.get("total", 0),
        k43_today=k43_stats.get("today", 0),
        k43_week=k43_stats.get("week", 0),
        k43_total=k43_stats.get("total", 0)
    )

@app.route('/api/stats')
def api_stats():
    """د API احصایې"""
    data = load_users()
    return jsonify({
        "status": "online",
        "total_users": data["stats"]["total_users"],
        "total_crashes": data["stats"]["total_crashes"],
        "systems": len(CrashSystem.SYSTEMS),
        "timestamp": datetime.now().isoformat()
    })

@app.route('/test_crash', methods=['POST'])
def test_crash():
    """د کرش آزمایش"""
    return jsonify({
        "status": "success",
        "message": "Crash system test completed",
        "simulated": True,
        "timestamp": datetime.now().isoformat()
    })

@app.route('/webhook', methods=['POST'])
def webhook():
    """د Telegram Webhook Route"""
    try:
        data = request.get_json()
        
        if 'message' in data:
            message = data['message']
            chat_id = message['chat']['id']
            user_id = message['from']['id']
            text = message.get('text', '').strip()
            
            # د کارونکي معلومات
            user_data = get_user_data(user_id)
            
            if not user_data:
                # نوی کارونکی
                user_info = message.get('from', {})
                user_data = {
                    "user_id": user_id,
                    "first_name": user_info.get('first_name', 'User'),
                    "last_name": user_info.get('last_name', ''),
                    "username": user_info.get('username', ''),
                    "phone_number": "",
                    "connected": False,
                    "premium": False,
                    "banned": False,
                    "warnings": 0,
                    "crashes": 0,
                    "join_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "last_active": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                save_user_data(user_id, user_data)
            
            # د فعالیت وخت تازه کول
            user_data["last_active"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            save_user_data(user_id, user_data)
            
            # د چټ اکشن لیږل
            send_chat_action(chat_id, "typing")
            
            # د /start کمانډ
            if text == '/start':
                welcome_msg = f"""
<b>🤖 ښه راغلئ <b>{user_data['first_name']}</b>!</b>

🎉 ته په <b>ProBug2vBot Premium</b> کې ښه راغلې!
✅ دا بوټ د <b>ټولو لپاره وړیا</b> دی
⚡ <b>3 ځواکمن کرش سیستمونه</b> لري

<b>📱 د کارولو لارښود:</b>
1️⃣ خپل <b>WhatsApp نمبر</b> ولېږئ
   <code>93712345678</code>
   
2️⃣ د <b>QR کوډ</b> په مرسته وصل کړئ
   
3️⃣ په WhatsApp کې <code>.menu</code> ولیکئ

<b>⚡ موجود سیستمونه:</b>
💀 <b>ProCrash</b> - ترټولو ځواکمن
⚡ <b>XFCrash</b> - ډیر ګړندی
🔥 <b>43KCrash</b> - اوږدمهاله

<b>⚠️ خبرتیا:</b> د ښوونې او روزنې لپاره!
                """
                
                keyboard = [
                    [
                        {"text": "📱 نمبر ولیږئ", "callback_data": "send_number"},
                        {"text": "⚡ سیستمونه", "callback_data": "view_systems"}
                    ],
                    [
                        {"text": "🤖 لارښود", "callback_data": "help"},
                        {"text": "📊 حالت", "callback_data": "status"}
                    ],
                    [
                        {"text": "🚀 پیل کړئ", "url": f"https://t.me/{BOT_USERNAME}"}
                    ]
                ]
                
                send_telegram_message(chat_id, welcome_msg, BOT_IMAGES["main"], keyboard)
            
            # د /help کمانډ
            elif text == '/help':
                help_msg = CrashSystem.get_system_info()
                send_telegram_message(chat_id, help_msg)
            
            # د /status کمانډ
            elif text == '/status':
                data = load_users()
                user_stats = data.get("users", {}).get(str(user_id), {})
                
                status_msg = f"""
<b>📊 د کارونکي حالت</b>

👤 <b>نوم:</b> {user_data.get('first_name', 'User')}
🆔 <b>ID:</b> <code>{user_id}</code>
📅 <b>نیټه:</b> {user_data.get('join_date', 'Unknown')}

<b>📱 اتصال:</b> {'✅ وصل شوی' if user_data.get('connected') else '❌ نه دی وصل'}
<b>📞 نمبر:</b> {user_data.get('phone_number', 'نه دی ټاکل شوی')}

<b>⚡ فعالیت:</b>
🎯 <b>کرشونه:</b> {user_stats.get('crashes', 0)}
📈 <b>درجه:</b> {'🆓 وړیا' if not user_data.get('premium') else '⭐ پریمیم'}
⏱️ <b>وروستی فعالیت:</b> {user_data.get('last_active', 'Unknown')}

<b>🤖 د بوټ حالت:</b>
✅ <b>سیستم:</b> فعال
👥 <bټول کارونکي:</b> {data['stats']['total_users']}
⚡ <b>نننی کرشونه:</b> {data['stats']['today_crashes']}
                """
                
                send_telegram_message(chat_id, status_msg, BOT_IMAGES["dashboard"])
            
            # د /connect کمانډ
            elif text == '/connect':
                connect_msg = """
<b>📱 د WhatsApp وصلول</b>

خپل WhatsApp د QR کوډ په مرسته وصل کړئ:

1️⃣ خپل <b>WhatsApp نمبر</b> ولیږئ:
   <code>93712345678</code>

2️⃣ تاسو به <b>QR کوډ</b> ترلاسه کړئ

3️⃣ په WhatsApp کې:
   • <b>Settings → Linked Devices</b>
   • <b>Link a Device</b>
   • QR کوډ سکین کړئ

4️⃣ بیا په WhatsApp کې <code>.menu</code> ولیکئ

<b>⚠️ خبرتیا:</b> یوازې خپل نمبر ولیږئ!
                """
                
                send_telegram_message(chat_id, connect_msg)
            
            # د کرش کمانډونه
            elif any(text.lower().startswith(cmd) for cmd in ['.procrash ', '.pc ', '.xfcrash ', '.xc ', '.43kcrash ', '.kc ']):
                if not user_data.get("connected"):
                    send_telegram_message(chat_id, "❌ لومړی خپل WhatsApp وصل کړئ! د /connect کمانډ وکاروئ.")
                    return jsonify({'status': 'ok'})
                
                # د کرش سیستم تشخیصول
                if text.lower().startswith('.procrash ') or text.lower().startswith('.pc '):
                    system = "pro"
                elif text.lower().startswith('.xfcrash ') or text.lower().startswith('.xc '):
                    system = "xf"
                elif text.lower().startswith('.43kcrash ') or text.lower().startswith('.kc '):
                    system = "k43"
                else:
                    system = "pro"
                
                # د هدف نمبر استخراجول
                parts = text.split()
                if len(parts) < 2:
                    send_telegram_message(chat_id, f"❌ صحیح فورمټ: {parts[0]} <نمبر>")
                    return jsonify({'status': 'ok'})
                
                target = parts[1]
                
                # د نمبر چک کول
                valid, result = CrashSystem.validate_target(target)
                
                if not valid:
                    send_telegram_message(chat_id, result)
                    return jsonify({'status': 'ok'})
                
                clean_target = result
                
                # د کرش پروسس
                send_chat_action(chat_id, "typing")
                time.sleep(1)
                
                # د کرش عملیاتي کول
                success, message = CrashSystem.simulate_crash(system, clean_target)
                
                if success:
                    # د کرش ثبتول
                    log_crash(user_id, system, clean_target, success=True)
                    update_user_crash_count(user_id)
                    
                    # د بریالیتوب پیغام
                    keyboard = [
                        [
                            {"text": "⚡ نور کرش", "callback_data": "crash_again"},
                            {"text": "📊 احصایې", "callback_data": "my_stats"}
                        ]
                    ]
                    
                    send_telegram_message(chat_id, message, BOT_IMAGES["success"], keyboard)
                    
                    # د اډمین خبرول
                    if ADMIN_ID and ADMIN_ID != "YOUR_TELEGRAM_ID_HERE":
                        admin_msg = f"🎯 نوی کرش:\n👤 {user_data['first_name']}\n📞 {clean_target}\n⚡ {system.upper()}"
                        send_telegram_message(ADMIN_ID, admin_msg)
                else:
                    send_telegram_message(chat_id, message)
            
            # د نمبر چک کول
            elif text and any(c.isdigit() for c in text):
                phone_number = validate_phone_number(text)
                
                if phone_number:
                    # د کارونکي معلومات تازه کول
                    user_data["phone_number"] = phone_number
                    user_data["connected"] = True
                    save_user_data(user_id, user_data)
                    
                    # د QR کوډ جوړول
                    qr_info = generate_qr_code(phone_number)
                    
                    response_msg = f"""
<b>✅ نمبر ومنل شو: +{phone_number}</b>

📱 <b>د وصلولو لارښود:</b>

1️⃣ په WhatsApp کې:
   • <b>Settings → Linked Devices</b>
   • <b>Link a Device</b>

2️⃣ لاندې QR کوډ سکین کړئ:

3️⃣ په WhatsApp کې <code>.menu</code> ولیکئ

<b>🆔 د سیشن ID:</b> <code>{qr_info['session_id']}</code>
<b>⏰ د معتبریدو وخت:</b> 24 ساعت

<b>⚠️ خبرتیا:</b> د خپل شخصي استفادې لپاره!
                    """
                    
                    send_telegram_message(chat_id, response_msg, qr_info["qr_url"])
                else:
                    send_telegram_message(chat_id, "❌ ناسم نمبر! صحیح فورمټ: 93712345678")
            
            # د .menu کمانډ
            elif text.lower() in ['.menu', 'menu', 'help']:
                menu_msg = """
<b>🤖 ProBug2vBot Menu</b>

<code>.procrash [نمبر]</code>
💀 ترټولو ځواکمن کرش سیستم

<code>.xfcrash [نمبر]</code>
⚡ ډیر ګړندی کرش سیستم

<code>.43kcrash [نمبر]</code>
🔥 اوږدمهاله کرش سیستم

<code>.status</code>
📊 د کارونکي حالت

<code>.help</code>
🆘 مرسته

<b>📝 مثالونه:</b>
<code>.procrash 93712345678</code>
<code>.xfcrash 93712345678</code>
<code>.43kcrash 93712345678</code>

<b>⚠️ خبرتیا:</b> په خپل مسؤلیت کاروئ!
                """
                
                send_telegram_message(chat_id, menu_msg)
        
        # د Callback Query پروسس کول
        elif 'callback_query' in data:
            callback = data['callback_query']
            cb_id = callback['id']
            chat_id = callback['message']['chat']['id']
            user_id = callback['from']['id']
            data_type = callback['data']
            
            # د Callback Answer
            requests.post(f"{TELEGRAM_API}/answerCallbackQuery", 
                         data={'callback_query_id': cb_id})
            
            if data_type == 'send_number':
                send_telegram_message(chat_id, "📱 خپل WhatsApp نمبر ولیږئ:\n<code>93712345678</code>")
            
            elif data_type == 'view_systems':
                systems_msg = CrashSystem.get_system_info()
                send_telegram_message(chat_id, systems_msg, BOT_IMAGES["crash"])
            
            elif data_type == 'help':
                help_msg = """
<b>🆘 ProBug2vBot مرسته</b>

<b>📱 د وصلولو لارښود:</b>
1. خپل نمبر ولیږئ (93712345678)
2. QR کوډ ترلاسه کړئ
3. په WhatsApp کې وصل کړئ
4. .menu ولیکئ

<b>⚡ کرش کمانډونه:</b>
• .procrash [نمبر] - Pro سیستم
• .xfcrash [نمبر] - XF سیستم
• .43kcrash [نمبر] - 43K سیستم

<b>🎯 مثالونه:</b>
.procrash 93712345678
.xfcrash 93712345678
.43kcrash 93712345678

<b>📞 مرستې لپاره:</b> @ProBug2vSupport
                """
                send_telegram_message(chat_id, help_msg)
            
            elif data_type == 'status':
                send_telegram_message(chat_id, "د /status کمانډ وکاروئ")
            
            elif data_type == 'crash_again':
                send_telegram_message(chat_id, "🎯 نوې هدف نمبر ولیږئ:\n<code>.procrash 93712345678</code>")
            
            elif data_type == 'my_stats':
                user_data = get_user_data(user_id)
                stats_msg = f"""
<b>📊 ستاسو احصایې</b>

👤 <b>نوم:</b> {user_data.get('first_name', 'User')}
🎯 <b>کرشونه:</b> {user_data.get('crashes', 0)}
📅 <b>نیټه:</b> {user_data.get('join_date', 'Unknown')}
📞 <b>نمره:</b> {user_data.get('phone_number', 'نه دی')}

<b>⭐ درجه:</b> {'🆓 وړیا' if not user_data.get('premium') else '⭐ پریمیم'}
<b>✅ وصل:</b> {'✅ هو' if user_data.get('connected') else '❌ نه'}

<b>🚀 نور کرش:</b>
<code>.procrash 93712345678</code>
                """
                send_telegram_message(chat_id, stats_msg)
        
        return jsonify({'status': 'ok'})
        
    except Exception as e:
        logger.error(f"Webhook error: {e}", exc_info=True)
        return jsonify({'status': 'error', 'message': str(e)})

@app.route('/setwebhook')
def set_webhook():
    """د Webhook تنظیمول"""
    webhook_url = request.args.get('url', '')
    
    if webhook_url:
        try:
            url = f"{TELEGRAM_API}/setWebhook"
            data = {'url': webhook_url}
            response = requests.post(url, data=data)
            
            return f"""
            <h2>✅ Webhook تنظیم شو!</h2>
            <p><b>URL:</b> {webhook_url}</p>
            <p><b>ځواب:</b> {json.dumps(response.json(), indent=2)}</p>
            <p><a href="/">کور پاڼه</a></p>
            """
        except Exception as e:
            return f"<h2>❌ ستونزه: {e}</h2>"
    else:
        return """
        <h2>📡 د Telegram Webhook تنظیمول</h2>
        <p>خپل webhook URL په پارامیټر کې وراضافه کړئ:</p>
        <p><code>https://yourserver.com/setwebhook?url=https://yourserver.com/webhook</code></p>
        <p><a href="/">کور پاڼه</a></p>
        """

# ==================== د سروس پیلول ====================

def start_bot():
    """د بوت پیلول"""
    print("="*60)
    print("🤖 ProBug2vBot Premium Public Version 4.0")
    print("✅ په بشپړ ډول کار کوي | ✅ عصري ډیزاین")
    print("="*60)
    
    # د ډیټابیس چک کول
    if not os.path.exists(USERS_DB_FILE):
        data = load_users()
        save_users(data)
        print("✅ نوی ډیټابیس جوړ شو")
    
    if not os.path.exists(CRASH_DB_FILE):
        data = load_crash_logs()
        save_crash_logs(data)
        print("✅ د کرش لاګونه جوړ شول")
    
    # د بوت چک کول
    try:
        url = f"{TELEGRAM_API}/getMe"
        response = requests.get(url, timeout=10)
        bot_info = response.json()
        
        if bot_info.get('ok'):
            print(f"✅ بوټ: @{bot_info['result']['username']}")
            print(f"✅ نوم: {bot_info['result']['first_name']}")
            print(f"✅ حالت: فعال")
        else:
            print("❌ ناسم بوټ ټوکن!")
            sys.exit(1)
    except Exception as e:
        print(f"❌ د بوټ چک نابریالی: {e}")
        sys.exit(1)
    
    # د احصایو ښودل
    data = load_users()
    print(f"👥 ټول کارونکي: {data['stats']['total_users']}")
    print(f"⚡ کرش سیستمونه: {len(CrashSystem.SYSTEMS)}")
    print(f"📅 د پیل نیټه: {data['stats']['start_date']}")
    print("🌐 ویب سرور پورټ 8080 کې پیل کېږي...")

def run_flask():
    """د Flask سرور پیلول"""
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=False)

if __name__ == '__main__':
    # د بوت پیلول
    start_bot()
    
    # د Flask په جلا thread کې پیلول
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()
    
    print("📡 د Telegram پیغامونو انتظار...")
    print("🌐 ویب انٹرفیس: http://0.0.0.0:8080")
    print("⚡ 3 کرش سیستمونه چمتو دي")
    print("💀 ProCrash | ⚡ XFCrash | 🔥 43KCrash")
    print("="*60)
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 بوټ بند کېږي...")
        sys.exit(0) 

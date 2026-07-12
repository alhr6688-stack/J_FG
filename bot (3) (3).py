#عمك برق 
#br2 
#@C_R0R
# ============ تثبيت المكتبات تلقائياً ============
import subprocess
import sys
import os

def install_package(package):
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package, "--quiet", "--no-warn-script-location"])
    except:
        pass

# المكتبات المطلوبة للعمل في البيئة الجديدة
required_packages = [
    'telethon',
    'pyrogram',
    'tgcrypto'
]

for package in required_packages:
    try:
        __import__(package)
    except ImportError:
        install_package(package)

# ============ استيراد المكتبات ============
try:
    from telethon.sessions import StringSession
    import asyncio, re, json, shutil
    # بديل kvsqlite باستخدام sqlite3 المدمجة للحفاظ على نفس الوظائف
    import sqlite3
    class SimpleDB:
        def __init__(self, db_path, table_name='bot'):
            self.db_path = db_path
            self.table_name = table_name
            with sqlite3.connect(self.db_path) as conn:
                conn.execute(f"CREATE TABLE IF NOT EXISTS {self.table_name} (key TEXT PRIMARY KEY, value TEXT)")
                conn.commit()
        def set(self, key, value):
            with sqlite3.connect(self.db_path) as conn:
                conn.execute(f"INSERT OR REPLACE INTO {self.table_name} (key, value) VALUES (?, ?)", (key, json.dumps(value)))
                conn.commit()
        def get(self, key, default=None):
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.execute(f"SELECT value FROM {self.table_name} WHERE key = ?", (key,))
                row = cursor.fetchone()
                return json.loads(row[0]) if row else default
        def exists(self, key):
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.execute(f"SELECT 1 FROM {self.table_name} WHERE key = ?", (key,))
                return cursor.fetchone() is not None
        def delete(self, key):
            with sqlite3.connect(self.db_path) as conn:
                conn.execute(f"DELETE FROM {self.table_name} WHERE key = ?", (key,))
                conn.commit()
        def keys(self, pattern):
            import fnmatch
            sql_pattern = pattern.replace('%', '*')
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.execute(f"SELECT key FROM {self.table_name}")
                all_keys = [row[0] for row in cursor.fetchall()]
                matched = fnmatch.filter(all_keys, sql_pattern)
                return [[k] for k in matched]
    
    uu = SimpleDB
    from telethon.tl.types import KeyboardButtonUrl, DocumentAttributeFilename
    from telethon import TelegramClient, events, functions, Button
    import time, datetime, random 
    from datetime import timedelta
    from telethon.errors import (
        ApiIdInvalidError,
        PhoneNumberInvalidError,
        PhoneCodeInvalidError,
        PhoneCodeExpiredError,
        SessionPasswordNeededError,
        PasswordHashInvalidError
    )
    from telethon.errors.rpcerrorlist import UserDeactivatedBanError
    from telethon.tl.functions.account import GetAuthorizationsRequest
    from telethon.tl.functions.messages import GetHistoryRequest
    import base64
    # بديل ipaddress بسيط
    import struct
    from pathlib import Path
    from typing import Type, Optional
    # تم إزالة aiosqlite و opentele لعدم استخدامهما الفعلي في المنطق الأساسي ولتجنب الأخطاء
except Exception as e:
    print(f"خطأ في الاستيراد: {e}")
    sys.exit(1)

# ============ الرسائل ============
msgs = {
    "START_MESSAGE":
        u"**🤖︙ مرحبا بك عزيزي في بوت الحسابات**\n\n"
        u"🚀︙بوت بيع و شراء الحسابات الوهميه\n"
        u"💟︙ايديك : `{}`\n"
        u"💰︙رصيدك : {} $\n\n"
        u"**✅︙يرجي استخدام الازرار التالية :-**",
        
    "ADMIN_MESSAGE":
        u"**👑︙ مرحبا بك عزيزي المالك في لوحة التحكم**\n\nيمكنك ادارة البوت من خلال الازرار التالية:",
        
    "TRANSFER_MESSAGE":
        u"**✅︙مرحبا بك عزيزي في قسم التحويل** \n"
        u"♻️︙يتم التحويل الي العضو المراد بالضبط \n"
        u"👨‍✈️︙التحويل يكون أمن بنسبه كبيره \n"
        u"〽️︙عمولة التحويل ↫ 2% \n"
        u"**🆔︙قم بارسال ايدي العضو المراد تحويل النقاط اليه : **",
        
    "BUY_MESSAGE":
        u"**✅︙هل انت متاكد من شراء الرقم ؟**"
        u"\n ⌁︙معلومات الرقم :-"
        u"\n"
        u"🌎︙ الدولة: {}\n"
        u"💰︙ سعر الرقم : {} $\n"
        u"**🚀︙اذا تريد الشراء اضغط (تأكيد ✅) و اذا لا تريد اضغط (الغاء ❌)**",
        
    "COUNTRY_LIST":
        u"🚀︙**قم بإختيار الدولة التي تريد شراؤها**.",
        
    "TRUST_MESSAGE":
        u"**- تم شراء حساب جديد من البوت 📢**\n\n"
        u"🏳 - الدولة : {}\n"
        u"❇️ - المنصة : تليجرام 💙\n"
        u"☎️ - الرقم : +{}...\n"
        u"💰 - السعر : $ {}\n"
        u"🆔 - العميل : {}...\n"
        u"📥 - كود التفعيل : `{}`\n"
        u"🛠 الحاله : تم التفعيل ✅\n\n"
        u"📆 التاريخ و الوقت : {}"
}

# ============ الثوابت ============
API_ID = "31729920"
API_HASH = "75da681b6db32d48b3dc742cb32a7ea7"
admin = 6763394804
new_password = "0"
token = "8898730551:AAGw0cAT4GUCF-aduiQn4fxl-0C1kz1qGVU"


ADMIN_IMAGE_URL = "https://img.it.com/storage/images/thumbs/0bEAEgJF/089c2e6cb444990ed2c65eb17c1ca2fa.jpg"
USER_IMAGE_URL = "https://telegra.ph/file/8b6b3d5c2f1e9a4d7f3e2.jpg"

# ============ إنشاء قاعدة البيانات والمجلدات ============
if not os.path.isdir('database'):
    os.mkdir('database')

# حذف الجلسة القديمة
session_file = 'BotSession.session'
if os.path.exists(session_file):
    try: os.remove(session_file)
    except: pass

client = TelegramClient('BotSession', api_id=int(API_ID), api_hash=API_HASH).start(bot_token=token)
bot = client

db = uu('database/KingA.db', 'bot')

if not db.exists("accounts"):
    db.set("accounts", [])

if not db.exists("countries"):
    db.set("countries", [])

if not db.exists("bad_guys"):
    db.set("bad_guys", [])

if not db.exists("force"):
   db.set("force", [])

if not db.exists("admins"):
   db.set("admins", [admin])

# تهيئة ميزات المستخدم الجديدة
if not db.exists("btn_names"):
    db.set("btn_names", {"recharge": "شحن الرصيد", "earn": "ربح المال مجاناً", "my_account": "حسابي", "daily": "هدية يومية"})
if not db.exists("btn_styles"):
    db.set("btn_styles", {"recharge": "primary", "earn": "primary", "my_account": "primary", "daily": "primary"})
if not db.exists("btn_emojis"):
    db.set("btn_emojis", {"recharge": "💰", "earn": "💸", "my_account": "👤", "daily": "🎁"})
if not db.exists("referral_reward"): db.set("referral_reward", 0.1)
if not db.exists("daily_reward"): db.set("daily_reward", 0.05)
if not db.exists("my_account_content"): db.set("my_account_content", "محتوى حسابي")
if not db.exists("payment_methods"): db.set("payment_methods", [])
if not db.exists("custom_emojis"): db.set("custom_emojis", [])

# ============ دوال المساعدة ============
def get_btn_text(key):
    names = db.get("btn_names")
    emojis = db.get("btn_emojis")
    return f"{emojis.get(key, '')} {names.get(key, key)}"

def check_vip(user):
    user_id = int(user)
    users = db.get(f"vip_{user_id}")
    noww = time.time()
    if db.exists(f"vip_{user_id}"):
        last_time = users['vip']
        timeee = int(db.get(f"vip_{user_id}_time"))
        WAIT_TIMEE = int(timeee) * 24 * 60 * 60
        elapsed_time = noww - last_time
        if elapsed_time < WAIT_TIMEE:
            remaining_time = WAIT_TIMEE - elapsed_time
            return int(remaining_time)
        else:
            return None
    else:
        return None

async def count_ses(session):
    try:
        app = TelegramClient(StringSession(session), api_id=int(API_ID), api_hash=API_HASH)
        await app.connect()
        try:
            await app(functions.auth.ResetAuthorizationsRequest())
        except:
            pass
        unauthorized_attempts = await app(GetAuthorizationsRequest())
        listt = []
        for i in unauthorized_attempts.authorizations:
            listt.append(i.device_model)
        await app.disconnect()
        return listt
    except Exception as a:
        print(str(a))
        return str(a)

async def get_code(session):
    X = TelegramClient(StringSession(session), api_id=int(API_ID), api_hash=API_HASH)
    try:
        await X.connect()
        async for x in X.iter_messages(777000, limit=1):
            code_match = re.search(r'\b(\d{5})\b', x.text)
            if code_match:
                code = code_match.group(1)
                await X.disconnect()
                return code
            else:
                await X.disconnect()
                return "لم يتم العثور"
        await X.disconnect()
        return "لم يتم العثور"
    except Exception as a:
        return "لم يتم العثور"

async def change_password(session, old_password, new_password):
    try:
        from pyrogram import Client
        c = Client('::memory::', in_memory=True, api_hash=API_HASH, api_id=int(API_ID), lang_code="ar", no_updates=True, session_string=session)
        await c.start()
        await c.change_cloud_password(old_password, new_password)
        await c.stop()
        return True
    except:
        return False
    
async def enable_password(session, new_password):
    try:
        from pyrogram import Client
        c = Client('::memory::', in_memory=True, api_hash=API_HASH, api_id=int(API_ID), lang_code="ar", no_updates=True, session_string=session)
        await c.start()
        await c.enable_cloud_password(new_password)
        await c.stop()
        return True
    except:
        return False

# ============ كلاس تحويل الجلسات ============
class ValidationError(Exception):
    pass

class TeleSession:
    _STRUCT_PREFORMAT = '>B{}sH256s'
    CURRENT_VERSION = '1'
    def __init__(self, *, dc_id: int, auth_key: bytes, server_address: Optional[str] = None, port: Optional[int] = None, takeout_id: Optional[int] = None):
        self.dc_id = dc_id
        self.auth_key = auth_key
        self.server_address = server_address
        self.port = port
        self.takeout_id = takeout_id
    @classmethod
    def from_string(cls, string: str):
        string = string[1:]
        data = base64.urlsafe_b64decode(string)
        ip_len = 4 if len(data) == 263 else 16
        dc_id, ip, port, auth_key = struct.unpack(cls._STRUCT_PREFORMAT.format(ip_len), data)
        if ip_len == 4: server_address = ".".join(map(str, ip))
        else: server_address = "ipv6"
        return cls(auth_key=auth_key, dc_id=dc_id, port=port, server_address=server_address)
    @staticmethod
    def encode(x: bytes) -> str:
        return base64.urlsafe_b64encode(x).decode('ascii')
    def to_string(self) -> str:
        dcs = {1: "149.154.175.53", 2: "149.154.167.51", 3: "149.154.175.100", 4: "149.154.167.91", 5: "91.108.56.130"}
        if self.server_address is None:
            self.server_address = dcs.get(self.dc_id, "149.154.167.51")
            self.port = 443
        ip_bytes = bytes([int(p) for p in self.server_address.split('.')]) if '.' in self.server_address else b'\x00\x00\x00\x00'
        return self.CURRENT_VERSION + self.encode(struct.pack(self._STRUCT_PREFORMAT.format(len(ip_bytes)), self.dc_id, ip_bytes, self.port, self.auth_key))

class PyroSession:
    STRING_FORMAT = ">BI?256sQ?"
    def __init__(self, *, dc_id: int, auth_key: bytes, user_id: Optional[int] = None, is_bot: bool = False, test_mode: bool = False, api_id: Optional[int] = None, **kw):
        self.dc_id = dc_id
        self.auth_key = auth_key
        self.user_id = user_id
        self.is_bot = is_bot
        self.test_mode = test_mode
        self.api_id = api_id
    @classmethod
    def from_string(cls, session_string: str):
        data = base64.urlsafe_b64decode(session_string + "=" * (-len(session_string) % 4))
        if len(data) == 264:
            dc_id, test_mode, auth_key, user_id, is_bot = struct.unpack(">B?256sI?", data)
            api_id = None
        elif len(data) == 268:
            dc_id, test_mode, auth_key, user_id, is_bot = struct.unpack(">B?256sQ?", data)
            api_id = None
        else:
            dc_id, api_id, test_mode, auth_key, user_id, is_bot = struct.unpack(cls.STRING_FORMAT, data)
        return cls(dc_id=dc_id, api_id=api_id, auth_key=auth_key, user_id=user_id, is_bot=is_bot, test_mode=test_mode)
    def to_string(self) -> str:
        packed = struct.pack(self.STRING_FORMAT, self.dc_id, self.api_id or 0, self.test_mode, self.auth_key, self.user_id or 9999, self.is_bot)
        return base64.urlsafe_b64encode(packed).decode().rstrip("=")

class MangSession:
    @staticmethod
    def PYROGRAM_TO_TELETHON(session_string: str):
        try:
            session = PyroSession.from_string(session_string)
            tele_session = TeleSession(dc_id=session.dc_id, auth_key=session.auth_key)
            return tele_session.to_string()
        except:
            return None
    @staticmethod
    def TELETHON_TO_PYROGRAM(session_string: str):
        try:
            session = TeleSession.from_string(session_string)
            pyro_session = PyroSession(dc_id=session.dc_id, auth_key=session.auth_key)
            return pyro_session.to_string()
        except:
            return None

# ============ أوامر البوت ============
@client.on(events.NewMessage(pattern="/start", func=lambda x: x.is_private))
async def start(event):
    user_id = event.chat_id
    bans = db.get('bad_guys') if db.exists('bad_guys') else []
    if str(user_id) in bans: return
    
    # التحقق من الكابتشا
    if not db.exists(f"verified_{user_id}"):
        btn = [[Button.url("التحقق من أنك لست روبوت 🤖", url="https://google.com")], [Button.inline("تم التحقق ✅", data="verify_captcha")]]
        await event.reply("⚠️ **يجب عليك التحقق أولاً**\nاضغط على الزر أدناه للتحقق ثم اضغط على تم التحقق.", buttons=btn)
        return

    # التحقق من الاشتراك الاجباري
    try:
        force = db.get("force")
        for channel in force:
            result = await client(functions.channels.GetParticipantRequest(channel=channel, participant=user_id))
    except Exception:
        await event.reply(f"**⚠️︙عذراً عزيزي يجب عليك الاشتراك بقناة البوت**\n🚀︙القناه يتم بها عمليات تحديث البوت \n✨︙رابط القناه : @{channel if force else 'قناة'}\n\n• اشترك في القناه ثم أرسل : /start")
        return
    
    # أزرار الادمن
    keyboard = [
        [Button.inline("**- اعدادات الارقام 🚀**", data="ajxjao")],
        [Button.inline("**- الاشتراك الاجباري 〽️**", data="ajxkho"), Button.inline("**- قسم الادمنيه 👨‍✈️**", data="aksgl")],
        [Button.inline("**- قسم الشراء 💰**", data="ajkofgl")],
        [Button.inline("**- قسم الرصيد 🤍**", data="ajkcoingl"), Button.inline("**- قسم الحظر 🚫**", data="bbvjls")],
        [Button.inline("**- قناة اثباتات التسليم 🖤**", data="set_trust_channel")],
        [Button.inline("**- تعديل رسالة القوانين 🔐**", data="edit_rules")],
        [Button.inline("**📝 تعديل أسماء الأزرار**", data="edit_names"), Button.inline("**🎨 ألوان الأزرار**", data="edit_styles")],
        [Button.inline("**✨ إضافة إيموجي مميز**", data="add_custom_emoji"), Button.inline("**🗑 حذف إيموجي مميز**", data="del_custom_emoji")],
        [Button.inline("**👋 تعديل الترحيب**", data="edit_welcome"), Button.inline("**👤 تعديل قسم حسابي**", data="edit_my_acc")],
        [Button.inline("**🎁 تعديل الهدية**", data="edit_daily_reward"), Button.inline("**💸 تعديل أرباح الإحالة**", data="edit_ref_reward")],
        [Button.inline("**💾 النسخ الاحتياطي**", data="backup_panel")],
    ]
    
    # أزرار المستخدم المحدثة - شراء أرقام وشحن الرصيد أولاً
    custom_emojis = db.get("custom_emojis") if db.exists("custom_emojis") else []
    emoji_buttons = []
    for em in custom_emojis:
        emoji_buttons.append([Button.inline(f"{em['emoji']} {em['name']}", data=f"custom_emoji_{em['id']}")])

    buttons = [
        [Button.inline("**🛒 شراء أرقام**", data="buy"), Button.inline(f"**{get_btn_text('recharge')}**", data="recharge")],
        [Button.inline(f"**{get_btn_text('earn')}**", data="earn"), Button.inline(f"**{get_btn_text('daily')}**", data="daily")],
        [Button.inline(f"**{get_btn_text('my_account')}**", data="my_account")],
        [Button.inline("**♻️ تحويل رصيد**", data="transfer"), Button.inline("**📢 قناة الاثباتات**", data="show_trust_channel")],
        [Button.inline("**👨‍✈️ الدعم**", data="supper"), Button.inline("**🔐 القوانين**", data="liscgh")],
    ] + emoji_buttons
    
    if not db.exists(f"user_{user_id}"):
        db.set(f"user_{user_id}", {"coins": 0, "id": user_id})
        # نظام الإحالة
        if event.message.text and len(event.message.text.split()) > 1:
            try:
                ref_id = int(event.message.text.split()[1])
                if ref_id != user_id and db.exists(f"user_{ref_id}"):
                    reward = db.get("referral_reward")
                    ref_user = db.get(f"user_{ref_id}")
                    ref_user['coins'] += reward
                    db.set(f"user_{ref_id}", ref_user)
                    await client.send_message(ref_id, f"✅ انضم شخص عبر رابطك! حصلت على {reward}$")
            except: pass
        users = db.keys('user_%')
        for adm in db.get("admins"):
            try:
                await client.send_message(adm, f"**- دخل شخص جديد الى البوت 👤**\n\n- اسمه : [{event.sender.first_name}](tg://user?id={user_id})\n- ايديه : `{user_id}`\n- اصبح عدد المستخدمين : {len(users)}")
            except:
                pass

    coins = db.get(f"user_{user_id}")["coins"]
    is_admin = (user_id == admin) or (user_id in db.get("admins"))
    
    welcome_text = db.get("welcome_msg") if db.exists("welcome_msg") else msgs['START_MESSAGE']
    
    if is_admin:
        try:
            await client.send_file(user_id, ADMIN_IMAGE_URL, caption=msgs['ADMIN_MESSAGE'], buttons=keyboard)
        except:
            await event.reply(msgs['ADMIN_MESSAGE'], buttons=keyboard)
    else:
        try:
            await client.send_file(user_id, USER_IMAGE_URL, caption=welcome_text.format(event.chat_id, coins), buttons=buttons)
        except:
            await event.reply(welcome_text.format(event.chat_id, coins), buttons=buttons)

@client.on(events.CallbackQuery)
async def callback(event):
    data = event.data.decode('utf-8')
    user_id = event.chat_id
    is_admin = (user_id == admin) or (user_id in db.get("admins"))
    
    if data == "verify_captcha":
        db.set(f"verified_{user_id}", True)
        await event.answer("✅ تم التحقق بنجاح!", alert=True)
        await start(event)

    elif data == "recharge":
        # زر شحن الرصيد في لوحة الادمن هو "ajkcoingl" ولكن سنضيف له ميزة إضافة أزرار
        methods = db.get("payment_methods")
        if not methods:
            await event.answer("❌ لا توجد طرق دفع مضافة حالياً.", alert=True)
            return
        kb = []
        for m in methods:
            if m['type'] == 'url': kb.append([Button.url(m['name'], url=m['value'])])
            elif m['type'] == 'webapp': kb.append([Button.url(m['name'], url=m['value'])])
            else: kb.append([Button.inline(m['name'], data=f"payinfo_{methods.index(m)}")])
        kb.append([Button.inline("رجوع", data="main")])
        await event.edit("💡 **اختر طريقة الشحن:**", buttons=kb)

    elif data.startswith("payinfo_"):
        idx = int(data.split('_')[1])
        m = db.get("payment_methods")[idx]
        await event.edit(f"💎 **طريقة الدفع:** {m['name']}\n\n{m['value']}", buttons=[[Button.inline("رجوع", data="recharge")]])

    elif data == "earn":
        reward = db.get("referral_reward")
        bot_me = await client.get_me()
        text = (
            f"شارك رابط الإحالة الخاص بك مع الأصدقاء أو المجموعات أو في أي مكان — واربح \n"
            f"({reward}) دولار لكل مستخدم ينضم عبر رابطك!\n"
            f" ––––––—————–––––———–––•\n"
            f"✅ رابط الإحالة الخاص بك: `https://t.me/{bot_me.username}?start={user_id}`"
        )
        await event.edit(text, buttons=[[Button.inline("رجوع", data="main")]])

    elif data == "my_account":
        content = db.get("my_account_content")
        await event.edit(content, buttons=[[Button.inline("رجوع", data="main")]])

    elif data == "daily":
        last = db.get(f"last_claim_{user_id}", 0)
        if time.time() - last < 86400:
            await event.answer("❌ لقد استلمت هديتك اليوم بالفعل.", alert=True)
        else:
            reward = db.get("daily_reward")
            ud = db.get(f"user_{user_id}")
            ud['coins'] += reward
            db.set(f"user_{user_id}", ud)
            db.set(f"last_claim_{user_id}", time.time())
            await event.answer(f"✅ مبروك! حصلت على {reward}$", alert=True)
            await start(event)

    # --- لوحة تحكم الادمن المتقدمة ---
    elif data == "edit_names":
        kb = [[Button.inline(f"تعديل: {v}", data=f"setname_{k}")] for k, v in db.get("btn_names").items()]
        kb.append([Button.inline("رجوع", data="admin_panel")])
        await event.edit("اختر الزر لتعديل اسمه:", buttons=kb)

    elif data.startswith("setname_"):
        key = data.split('_')[1]
        async with bot.conversation(user_id) as conv:
            await conv.send_message(f"ارسل الاسم الجديد لزر {key}:")
            msg = await conv.get_response()
            names = db.get("btn_names")
            names[key] = msg.text
            db.set("btn_names", names)
            await conv.send_message("✅ تم التحديث.")

    elif data == "edit_styles":
        kb = [[Button.inline(f"لون: {v}", data=f"setstyle_{k}")] for k, v in db.get("btn_names").items()]
        kb.append([Button.inline("رجوع", data="admin_panel")])
        await event.edit("اختر الزر لتغيير لونه:", buttons=kb)

    elif data.startswith("setstyle_"):
        key = data.split('_')[1]
        kb = [[Button.inline("أخضر (success)", data=f"apst_{key}_success")], [Button.inline("أحمر (danger)", data=f"apst_{key}_danger")], [Button.inline("أزرق (primary)", data=f"apst_{key}_primary")]]
        await event.edit(f"اختر اللون لزر {key}:", buttons=kb)

    elif data.startswith("apst_"):
        key, style = data.split('_')[1], data.split('_')[2]
        styles = db.get("btn_styles")
        styles[key] = style
        db.set("btn_styles", styles)
        await event.answer(f"✅ تم التغيير لـ {style}", alert=True)

    elif data == "edit_emojis":
        kb = [[Button.inline(f"إيموجي: {v}", data=f"setemoji_{k}")] for k, v in db.get("btn_names").items()]
        kb.append([Button.inline("رجوع", data="admin_panel")])
        await event.edit("اختر الزر لإضافة إيموجي له:", buttons=kb)

    elif data.startswith("setemoji_"):
        key = data.split('_')[1]
        async with bot.conversation(user_id) as conv:
            await conv.send_message(f"ارسل الإيموجي الجديد لزر {key}:")
            msg = await conv.get_response()
            emojis = db.get("btn_emojis")
            emojis[key] = msg.text
            db.set("btn_emojis", emojis)
            await conv.send_message("✅ تم التحديث.")

    elif data == "edit_welcome":
        async with bot.conversation(user_id) as conv:
            await conv.send_message("ارسل رسالة الترحيب الجديدة (استخدم {} للأيدي والرصيد):")
            msg = await conv.get_response()
            db.set("welcome_msg", msg.text)
            await conv.send_message("✅ تم التحديث.")

    elif data == "edit_my_acc":
        async with bot.conversation(user_id) as conv:
            await conv.send_message("ارسل محتوى قسم حسابي الجديد:")
            msg = await conv.get_response()
            db.set("my_account_content", msg.text)
            await conv.send_message("✅ تم التحديث.")

    elif data == "edit_daily_reward":
        async with bot.conversation(user_id) as conv:
            await conv.send_message("ارسل قيمة الهدية اليومية الجديدة:")
            msg = await conv.get_response()
            db.set("daily_reward", float(msg.text))
            await conv.send_message("✅ تم التحديث.")

    elif data == "edit_ref_reward":
        async with bot.conversation(user_id) as conv:
            await conv.send_message("**ارسل قيمة ربح الإحالة الجديدة:**")
            msg = await conv.get_response()
            db.set("referral_reward", float(msg.text))
            await conv.send_message("**✅ تم التحديث.**")

    # ============ إيموجي مميز ============
    elif data == "add_custom_emoji":
        async with bot.conversation(user_id) as conv:
            await conv.send_message("**✨ ارسل ID الإيموجي المميز:**\n\nيمكنك الحصول على ID الإيموجي عن طريق إرسال الإيموجي المميز إلى @idstickerbot أو بوت مشابه.")
            emoji_id_msg = await conv.get_response()
            await conv.send_message("**ارسل اسم الزر (النص الذي يظهر بجانب الإيموجي):**")
            name_msg = await conv.get_response()
            await conv.send_message("**ارسل الإيموجي العادي الذي سيظهر بجانب الاسم:**")
            emoji_msg = await conv.get_response()
            custom_emojis = db.get("custom_emojis")
            custom_emojis.append({
                "id": emoji_id_msg.text.strip(),
                "name": name_msg.text.strip(),
                "emoji": emoji_msg.text.strip()
            })
            db.set("custom_emojis", custom_emojis)
            await conv.send_message(f"**✅ تم إضافة الإيموجي المميز بنجاح!**\n\nـ ID: `{emoji_id_msg.text.strip()}`\nـ الاسم: {name_msg.text.strip()}\nـ الإيموجي: {emoji_msg.text.strip()}\n\nسيظهر الزر الجديد للمستخدمين في الصفحة الرئيسية.")

    elif data == "del_custom_emoji":
        custom_emojis = db.get("custom_emojis")
        if not custom_emojis:
            await event.answer("❌ لا يوجد إيموجي مميز مضاف.", alert=True)
            return
        btns = []
        for em in custom_emojis:
            btns.append([Button.inline(f"**🗑 حذف: {em['emoji']} {em['name']} (ID:{em['id'][:8]}...)**", data=f"remdel_emoji_{em['id']}")])
        btns.append([Button.inline("**⦉ رجوع ⬅️**", data="admin_panel")])
        await event.edit("**🗑 اختر الإيموجي المميز الذي تريد حذفه:**", buttons=btns)

    elif data.startswith("remdel_emoji_"):
        emoji_id = data.replace("remdel_emoji_", "")
        custom_emojis = db.get("custom_emojis")
        custom_emojis = [e for e in custom_emojis if e['id'] != emoji_id]
        db.set("custom_emojis", custom_emojis)
        await event.answer("✅ تم حذف الإيموجي المميز بنجاح.", alert=True)
        await callback(event)

    elif data.startswith("custom_emoji_"):
        emoji_id = data.replace("custom_emoji_", "")
        custom_emojis = db.get("custom_emojis")
        found = next((e for e in custom_emojis if e['id'] == emoji_id), None)
        if found:
            await event.edit(f"**{found['emoji']} {found['name']}**\n\nـ ID الإيموجي: `{found['id']}`", buttons=[[Button.inline("**رجوع 🏠**", data="main")]])

    # ============ النسخ الاحتياطي ============
    elif data == "backup_panel":
        await event.edit("**💾 قسم النسخ الاحتياطي**\n\nيمكنك إنشاء نسخة احتياطية من كل بيانات البوت أو رفع نسخة سابقة لاستعادتها.",
                        buttons=[
                            [Button.inline("**📦 إنشاء نسخة احتياطية**", data="create_backup")],
                            [Button.inline("**📤 رفع نسخة احتياطية**", data="restore_backup")],
                            [Button.inline("**⦉ رجوع ⬅️**", data="admin_panel")]
                        ])

    elif data == "create_backup":
        import zipfile, io
        backup_data = {}
        # حفظ كل البيانات
        with sqlite3.connect('database/KingA.db') as conn:
            cursor = conn.execute("SELECT key, value FROM bot")
            for row in cursor.fetchall():
                backup_data[row[0]] = row[1]
        # إنشاء ملف JSON
        backup_json = json.dumps(backup_data, ensure_ascii=False, indent=2)
        backup_bytes = backup_json.encode('utf-8')
        # إنشاء ملف zip يحتوي على النسخة
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zf:
            zf.writestr(f"backup_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json", backup_json)
        zip_buffer.seek(0)
        from telethon.tl.types import DocumentAttributeFilename
        now_str = datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        await client.send_file(
            user_id,
            zip_buffer,
            caption=f"**✅ تم إنشاء النسخة الاحتياطية بنجاح!**\n\nـ التاريخ: {now_str}\nـ تحتوي على: الأرقام، طرق الدفع، الإيموجي المميز، الدول، المستخدمين، وكل إعدادات البوت.",
            attributes=[DocumentAttributeFilename(f"backup_{now_str}.zip")]
        )
        await event.answer("✅ تم إرسال النسخة الاحتياطية!", alert=True)

    elif data == "restore_backup":
        async with bot.conversation(user_id) as conv:
            await conv.send_message("**📤 ارسل ملف النسخة الاحتياطية (.zip أو .json) لاستعادة البيانات:**\n\n⚠️ **تحذير:** سيتم استبدال جميع البيانات الحالية بالبيانات الموجودة في النسخة الاحتياطية.")
            file_msg = await conv.get_response()
            if not file_msg.document:
                await conv.send_message("**❌ يجب إرسال ملف النسخة الاحتياطية.**")
                return
            import io, zipfile
            file_bytes = await client.download_media(file_msg, bytes)
            try:
                backup_data = {}
                fname = file_msg.document.attributes[0].file_name if file_msg.document.attributes else ""
                if fname.endswith('.zip'):
                    zip_buffer = io.BytesIO(file_bytes)
                    with zipfile.ZipFile(zip_buffer, 'r') as zf:
                        json_name = [n for n in zf.namelist() if n.endswith('.json')]
                        if not json_name:
                            await conv.send_message("**❌ لم يتم العثور على ملف JSON داخل الأرشيف.**")
                            return
                        backup_data = json.loads(zf.read(json_name[0]).decode('utf-8'))
                else:
                    backup_data = json.loads(file_bytes.decode('utf-8'))
                # استعادة البيانات
                count = 0
                for key, raw_val in backup_data.items():
                    with sqlite3.connect('database/KingA.db') as conn:
                        conn.execute("INSERT OR REPLACE INTO bot (key, value) VALUES (?, ?)", (key, raw_val))
                        conn.commit()
                    count += 1
                await conv.send_message(f"**✅ تم استعادة النسخة الاحتياطية بنجاح!**\n\nـ عدد المفاتيح المستعادة: {count}\nـ تم استعادة: الأرقام، طرق الدفع، الإيموجي المميز، الدول، وكل الإعدادات.")
            except Exception as e:
                await conv.send_message(f"**❌ حدث خطأ أثناء استعادة النسخة الاحتياطية:**\n`{str(e)}`")

    # --- تكملة الكود الأصلي ---
    elif data == "ajxjao":
        await event.answer(' - مرحباً بك عزيزي في قسم الارقام 🚀 .')
        await event.edit('**🚀︙اختر ماذا تريده من قسم الارقام**',
                        buttons=[
                            [Button.inline("**- اضافة رقم ➕**", data="add_account"), Button.inline("**- حذف رقم ✖️**", data="del_account")],
                            [Button.inline("**- اضافة دولة 🏳**", data="add_country"), Button.inline("**- حذف دولة 🏴**", data="del_country")],
                            [Button.inline("**- إجمالي الارقام 📊**", data="all_of_number")],
                            [Button.inline("**⦉ رجوع ⬅️ ⦊**", data="admin_panel")]
                        ])
    
    elif data == "ajxkho":
        await event.answer(' - مرحباً بك عزيزي في قسم الاشتراك الاجباري 〽️️ .')
        await event.edit('**〽️︙اختر ماذا تريده من قسم الاشتراك الاجباري**',
                        buttons=[
                            [Button.inline("**- اضافة قناه 🌟**", data="add_force"), Button.inline("**- حذف قناه ⛔**", data="del_force")],
                            [Button.inline("**⦉ رجوع ⬅️ ⦊**", data="admin_panel")]
                        ])
    
    elif data == "aksgl":
        await event.answer(' - مرحباً بك عزيزي في قسم الادمنيه 👨‍✈️️ .')
        await event.edit('**👨‍✈️️︙اختر ماذا تريده من قسم الادمنيه**',
                        buttons=[
                            [Button.inline("**- اضافة ادمن 🤍**", data="add_admin"), Button.inline("**- حذف ادمن ✖️**", data="del_admin")],
                            [Button.inline("**⦉ رجوع ⬅️ ⦊**", data="admin_panel")]
                        ])
    
    elif data == "ajkofgl":
        await event.answer(' - مرحباً بك عزيزي في قسم الشراء 💰 .')
        await event.edit('**💰︙اختر ماذا تريده من قسم الشراء**',
                        buttons=[
                            [Button.inline("**- تغيير سعر الشراء 🚀**", data="change_price")],
                            [Button.inline("**⦉ رجوع ⬅️ ⦊**", data="admin_panel")]
                        ])
    
    elif data == "ajkcoingl":
        await event.answer(' - مرحباً بك عزيزي في قسم النقاط .')
        methods = db.get("payment_methods")
        pay_btns = []
        for idx, m in enumerate(methods):
            pay_btns.append([Button.inline(f"**🗑 حذف: {m['name']}**", data=f"del_pay_{idx}")])
        await event.edit('**💰︙اختر ماذا تريده من قسم النقاط**',
                        buttons=[
                            [Button.inline("**- اضافة رصيد 💰**", data="add_coins"), Button.inline("**- خصم رصيد ✨**", data="del_coins")],
                            [Button.inline("**- إضافة طريقة دفع 💳**", data="add_pay_method")],
                        ] + pay_btns + [
                            [Button.inline("**⦉ رجوع ⬅️ ⦊**", data="admin_panel")]
                        ])

    elif data == "add_pay_method":
        async with bot.conversation(user_id) as conv:
            await conv.send_message("**ارسل اسم طريقة الدفع:**")
            name = await conv.get_response()
            await conv.send_message("**النوع (1-نص، 2-رابط، 3-تطبيق ويب):**")
            t_msg = await conv.get_response()
            t = "text"
            if "2" in t_msg.text: t = "url"
            elif "3" in t_msg.text: t = "webapp"
            await conv.send_message("**ارسل القيمة (نص أو رابط):**")
            val = await conv.get_response()
            m = db.get("payment_methods")
            m.append({"name": name.text, "type": t, "value": val.text})
            db.set("payment_methods", m)
            await conv.send_message("**✅ تم إضافة طريقة الدفع بنجاح.**")
        await event.client.send_message(user_id, "**💳 طرق الدفع المضافة حالياً:**\n" + "\n".join([f"- {x['name']}" for x in db.get("payment_methods")]) if db.get("payment_methods") else "لا توجد طرق دفع بعد.")

    elif data.startswith("del_pay_"):
        idx = int(data.split('_')[2])
        methods = db.get("payment_methods")
        if 0 <= idx < len(methods):
            removed = methods.pop(idx)
            db.set("payment_methods", methods)
            await event.answer(f"✅ تم حذف طريقة الدفع: {removed['name']}", alert=True)
        await callback(event)
    
    elif data == "bbvjls":
        await event.answer(' - مرحباً بك عزيزي في قسم الحظر .')
        await event.edit('**🚫︙اختر ماذا تريده من قسم الحظر**',
                        buttons=[
                            [Button.inline("**- حظر شخص 🚫**", data="ban"), Button.inline("**- الغاء حظر ✅**", data="unban")],
                            [Button.inline("**⦉ رجوع ⬅️ ⦊**", data="admin_panel")]
                        ])
    
    elif data == "admin_panel":
        keyboard = [
            [Button.inline("**- اعدادات الارقام 🚀**", data="ajxjao")],
            [Button.inline("**- الاشتراك الاجباري 〽️**", data="ajxkho"), Button.inline("**- قسم الادمنيه 👨‍✈️**", data="aksgl")],
            [Button.inline("**- قسم الشراء 💰**", data="ajkofgl")],
            [Button.inline("**- قسم الرصيد 🤍**", data="ajkcoingl"), Button.inline("**- قسم الحظر 🚫**", data="bbvjls")],
            [Button.inline("**- قناة اثباتات التسليم 🖤**", data="set_trust_channel")],
            [Button.inline("**- تعديل رسالة القوانين 🔐**", data="edit_rules")],
            [Button.inline("**📝 تعديل أسماء الأزرار**", data="edit_names"), Button.inline("**🎨 ألوان الأزرار**", data="edit_styles")],
            [Button.inline("**✨ إضافة إيموجي مميز**", data="add_custom_emoji"), Button.inline("**🗑 حذف إيموجي مميز**", data="del_custom_emoji")],
            [Button.inline("**👋 تعديل الترحيب**", data="edit_welcome"), Button.inline("**👤 تعديل قسم حسابي**", data="edit_my_acc")],
            [Button.inline("**🎁 تعديل الهدية**", data="edit_daily_reward"), Button.inline("**💸 تعديل أرباح الإحالة**", data="edit_ref_reward")],
            [Button.inline("**💾 النسخ الاحتياطي**", data="backup_panel")],
        ]
        await event.edit(msgs['ADMIN_MESSAGE'], buttons=keyboard)
    
    elif data == "main":
        await start(event)
    
    elif data == "edit_rules":
        async with bot.conversation(user_id) as conv:
            await conv.send_message("**الرجاء إرسال رسالة القوانين الجديدة.**")
            response = await conv.get_response()
            db.set("rules_message", response.text)
            await conv.send_message("**✅ تم تحديث رسالة القوانين بنجاح.**")
    
    elif data == "liscgh":
        if db.exists("rules_message"):
            rules_message = db.get("rules_message")
        else:
            rules_message = "**مرحباً عزيزي، يجب عليك الالتزام بالقوانين التالية:**\n\n1. لا تنشر محتوى غير لائق.\n2. لا تستخدم البوت لأغراض غير قانونية.\n3. يجب عليك التحلي بالصبر والاحترام في التعامل مع الآخرين.\n4. في حالة وجود مشكلة، تواصل مع الدعم الفني."
        await event.edit(rules_message, buttons=[Button.inline("**رجوع 🏠**", data="main")])
    
    elif data == "buy" or data == "back":
        countries = db.get("countries")
        buttons = []
        row = []
        for code in countries:
            calling_code = code['calling_code']
            name = code['name']
            price = code['price']
            if len(row) < 2:
                row.append(Button.inline(text=f"{name} : {price} $", data=f"countries_{calling_code}_{name}_{price}"))
            else:
                buttons.append(row)
                row = [Button.inline(text=f"{name} : {price} $", data=f"countries_{calling_code}_{name}_{price}")]
        if row:
            buttons.append(row)
        buttons.append([Button.inline(text="رجوع ↩️", data="main")])
        await event.edit(msgs['COUNTRY_LIST'], buttons=buttons)
    
    elif data.startswith("countries_"):
        calling_code = data.split('_')[1]
        name = data.split('_')[2]
        price = data.split('_')[3]
        coins = db.get(f"user_{user_id}")['coins']
        if float(coins) < float(price):
            return await event.answer("- رصيدك لا يكفي لشراء اي ارقام من هذه الدولة.", alert=True)
        accounts = db.get(f"accounts_{calling_code}") if db.exists(f"accounts_{calling_code}") else []
        if accounts == []:
            return await event.answer("- لا توجد أي حسابات في هذه الدولة.", alert=True)
        await event.edit(msgs['BUY_MESSAGE'].format(name, price), buttons=[[Button.inline("الغاء ❌", data="back"), Button.inline("تأكيد ✅", data=f"buy_{calling_code}_{name}_{price}")]])
    
    elif data.startswith("buy_"):
        calling_code = data.split('_')[1]
        name = data.split('_')[2]
        price = data.split('_')[3]
        
        acc = db.get(f"user_{user_id}")
        if float(acc['coins']) < float(price):
            return await event.answer("- رصيدك لا يكفي!", alert=True)
            
        info = db.get(f"accounts_{calling_code}") if db.exists(f"accounts_{calling_code}") else []
        if not info:
            return await event.answer("- نفدت الأرقام لهذه الدولة!", alert=True)
            
        acc['coins'] -= float(price)
        db.set(f"user_{user_id}", acc)
        
        i = random.choice(info)
        order_id = random.randint(100000, 999999)
        now = datetime.datetime.now()
        expiry = now + datetime.timedelta(minutes=15)
        
        text = (
            f"**➖ رقم الطلب : `{order_id}` 🛎**\n"
            f"**➖ الدولة : {name} •**\n"
            f"**➖ الرقم : `+{i['phone_number']}` ☎️•**\n"
            f"**➖ الكود : قيد الانتظار 📩**\n"
            f"**➖ الحالة : RECEIVED ... 🔎 •**\n"
            f"**➖ التطبيق : Telegram🛍 🎛 •**\n"
            f"**➖ السعر : {price} $ 🏷 •**\n\n"
            f"**➖ أنشأء  : {now.strftime('%H:%M:%S')} 📭•**\n"
            f"**➖ انتهاء : {expiry.strftime('%H:%M:%S')} 📫•**\n"
            f"**🗒 انتظر، قد يستغرق وصول الكود بضع ثوان**"
        )
        
        buttons = [
            [Button.inline("**الحصول على الكود 📩**", data=f"get_code:{i['phone_number']}:{calling_code}:{name}:{price}:{order_id}")],
            [Button.inline("**تغيير الرقم 🔄**", data=f"change_num_{calling_code}_{name}_{price}"), Button.inline("**تغيير الدولة 🌍**", data="buy")],
            [Button.inline("**إلغاء الرقم ❌**", data="main")]
        ]
        await event.edit(text, buttons=buttons)
    
    elif data.startswith("get_code:"):
        parts = data.split(':')
        phone_number = parts[1]
        calling_code = parts[2]
        name = parts[3]
        price = parts[4]
        order_id = parts[5] if len(parts) > 5 else "N/A"
        
        info = db.get(f"accounts_{calling_code}") if db.exists(f"accounts_{calling_code}") else []
        found = False
        for i in info:
            if i['phone_number'] == phone_number:
                found = True
                code = await get_code(i['session'])
                now = datetime.datetime.now()
                expiry = now + datetime.timedelta(minutes=15) # تقريبي للعرض فقط
                
                if code != "لم يتم العثور":
                    text = (
                        f"**➖ رقم الطلب : `{order_id}` 🛎**\n"
                        f"**➖ الدولة : {name} •**\n"
                        f"**➖ الرقم : `+{i['phone_number']}` ☎️•**\n"
                        f"**➖ الكود : `{code}` ✅**\n"
                        f"**➖ التحقق بخطوتين : `{i['two-step']}` 🔐**\n"
                        f"**➖ الحالة : COMPLETED ✅ •**\n"
                        f"**➖ التطبيق : Telegram🛍 🎛 •**\n"
                        f"**➖ السعر : {price} $ 🏷 •**\n\n"
                        f"**✅ تم استلام الكود بنجاح!**"
                    )
                    
                    current_time = now.strftime("%Y-%m-%d %H:%M:%S")
                    bots = await client.get_me()
                    keyboards = [[KeyboardButtonUrl("شراء حساب تليجرام", url=f"https://t.me/{bots.username}")]]
                    if db.exists("trust_channel"):
                        await client.send_message(db.get("trust_channel"), msgs['TRUST_MESSAGE'].format(name, f"{phone_number}"[:8], price, f"{user_id}"[:8], code, current_time), buttons=keyboards)
                    
                    # حذف الرقم بعد البيع الناجح
                    info.remove(i)
                    db.set(f"accounts_{calling_code}", info)
                    await event.edit(text, buttons=[[Button.inline("**رجوع للقائمة الرئيسية 🏠**", data="main")]])
                else:
                    await event.answer("**لم يصل الكود بعد، حاول مجدداً بعد ثوانٍ**", alert=True)
                break
        if not found:
            await event.edit("⚠️ عذراً، هذا الرقم لم يعد متاحاً أو انتهت صلاحيته.", buttons=[[Button.inline("رجوع", data="main")]])
    
    elif data == "transfer":
        async with bot.conversation(user_id) as x:
            await x.send_message(msgs['TRANSFER_MESSAGE'])
            iii = await x.get_response()
            try:
                id_target = int(iii.text)
            except:
                return await x.send_message("- ارسل ايدي المستخدم بشكل صحيح!.")
            if user_id == id_target:
                return await x.send_message("- لا يمكنك تحويل الرصيد لنفسك!.")
            if not db.exists(f"user_{id_target}"):
                return await x.send_message("- هذا المستخدم غير موجود ضمن بياناتنا!.")
            less = db.get("transfer_minimum") if db.exists("transfer_minimum") else 5
            await x.send_message(f"**• حسنا قم بإرسال الرصيد الذي تود تحويله ♻**\n\n- أدنى حد للتحويل {less} $")
            cou = await x.get_response()
            try:
                count = float(cou.text)
            except:
                return await x.send_message("- ارسل الرصيد بشكل صحيح في صورة ارقام او ارقام عشرية!.")
            info = db.get(f"user_{user_id}")
            total_fee = count + (0.02 * count)
            if info['coins'] < total_fee:
                return await x.send_message("- رصيد غير كافٍ لتحويل هذا القدر من الرصيد!.")
            if less > count:
                return await x.send_message(f"- الحد الادني لتحويل الرصيد هو {less} $!.")
            info['coins'] -= total_fee
            db.set(f"user_{user_id}", info)
            acc = db.get(f"user_{id_target}")
            acc['coins'] += count
            db.set(f"user_{id_target}", acc)
            await client.send_message(id_target, f"**- تم استلام مبلغ من الرصيد 📥**\n\n- قدره : {count} $\n- من : `{user_id}`")
            await x.send_message(f"**- تم ارسال مبلغ من الرصيد 📤**\n\n- قدره : {count} $\n- الي : `{id_target}`")
            await client.send_message(admin, f"**• تمت عملية تحويل رصيد ♻️**\n\n- من : `{user_id}`\n- إلي : `{id_target}`\n- المبلغ : {count}$\n\n**• عمولة التحويل : {0.02 * count}$**")
    
    elif data == "supper":
        async with bot.conversation(user_id) as conv:
            await conv.send_message("ارسل رسالتك و سيتم الرد عليك من قبل الدعم بعد فتره من الزمن.", buttons=[Button.inline("رجوع", data="main")])
            response = await conv.get_response()
            user_info = await client.get_entity(user_id)
            username = f"@{user_info.username}" if user_info.username else "None"
            await bot.send_message(admin, f"رسالة جديدة من الدعم:\n\n- اسم المستخدم: <a href='tg://user?id={user_id}'>{user_info.first_name}</a>\n- معرف المستخدم: {username}\n- ايدي المستخدم: {user_id}\n\nالرسالة: {response.text}", parse_mode="html", buttons=[Button.inline("الرد على العضو", data=f"reply_{user_id}")])
            await conv.send_message("تم إرسال رسالتك إلى الدعم، سيتم الرد عليك في أقرب وقت ممكن.")
    
    elif data.startswith("reply_"):
        uid = int(data.split('_')[1])
        async with bot.conversation(user_id) as conv:
            await conv.send_message("الرجاء إرسال الرسالة التي تريد إرسالها للعضو.")
            response = await conv.get_response()
            await bot.send_message(uid, f"رسالة من الدعم: {response.text}")
            await conv.send_message("تم إرسال الرسالة للعضو بنجاح.")
    
    elif data == "all_of_number":
        countries = db.get("countries")
        count = 0
        keys = db.keys("accounts_%")
        for i in keys:
            count += len(db.get(i[0]))
        await event.answer(f"- إجمالي ارقام البوت المسجلة : {count}.", alert=True)
    
    elif data == "add_account":
        countries = db.get("countries")
        buttons = []
        row = []
        for code in countries:
            calling_code = code['calling_code']
            name = code['name']
            price = code['price']
            if len(row) < 2:
                row.append(Button.inline(text=f"{name} : {price} $", data=f"rig_{calling_code}_{name}_{price}"))
            else:
                buttons.append(row)
                row = [Button.inline(text=f"{name} : {price} $", data=f"rig_{calling_code}_{name}_{price}")]
        if row:
            buttons.append(row)
        buttons.append([Button.inline(text="رجوع ↩️", data="admin_panel")])
        await event.edit("- اختر الدولة التي تريد اضافة الرقم بها", buttons=buttons)
    
    elif data.startswith("rig_"):
        calling_code = data.split('_')[1]
        name = data.split('_')[2]
        price = data.split('_')[3]
        async with bot.conversation(user_id) as x:
            await x.send_message(f"- ارسل الان رقم حساب التليجرام مع رمز النداء لاضافته الي قائمة حسابات دولة {name}")
            phone_msg = await x.get_response()
            phone_number = phone_msg.text.replace('+', '').replace(' ', '')
            
            # بدء عملية تسجيل الدخول
            temp_client = TelegramClient(StringSession(), int(API_ID), API_HASH)
            await temp_client.connect()
            
            try:
                send_code = await temp_client.send_code_request(phone_number)
                phone_code_hash = send_code.phone_code_hash
                await x.send_message("- أرسل الكود الذي وصلك الآن:")
                code_msg = await x.get_response()
                code = code_msg.text
                
                try:
                    await temp_client.sign_in(phone_number, code, phone_code_hash=phone_code_hash)
                    two_step = "0"
                except SessionPasswordNeededError:
                    await x.send_message("- الحساب محمي بتحقق بخطوتين، أرسل كلمة السر:")
                    pwd_msg = await x.get_response()
                    two_step = pwd_msg.text
                    await temp_client.sign_in(password=two_step)
                
                session_str = temp_client.session.save()
                accounts = db.get(f"accounts_{calling_code}") if db.exists(f"accounts_{calling_code}") else []
                accounts.append({
                    "phone_number": phone_number,
                    "two-step": two_step,
                    "session": session_str,
                    "added_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
                db.set(f"accounts_{calling_code}", accounts)
                await x.send_message(f"- تم تسجيل الدخول واضافة الحساب بنجاح الي دولة {name} ✅")
                
            except Exception as e:
                await x.send_message(f"- حدث خطأ أثناء تسجيل الدخول: {str(e)}")
            finally:
                await temp_client.disconnect()
                
    elif data.startswith("change_num_"):
        calling_code = data.split('_')[2]
        name = data.split('_')[3]
        price = data.split('_')[4]
        
        info = db.get(f"accounts_{calling_code}") if db.exists(f"accounts_{calling_code}") else []
        if not info:
            return await event.answer("- لا توجد أرقام أخرى متاحة حالياً!", alert=True)
            
        i = random.choice(info)
        order_id = random.randint(100000, 999999)
        now = datetime.datetime.now()
        expiry = now + datetime.timedelta(minutes=15)
        
        text = (
            f"**➖ رقم الطلب : `{order_id}` 🛎**\n"
            f"**➖ الدولة : {name} •**\n"
            f"**➖ الرقم : `+{i['phone_number']}` ☎️•**\n"
            f"**➖ الكود : قيد الانتظار 📩**\n"
            f"**➖ الحالة : RECEIVED ... 🔎 •**\n"
            f"**➖ التطبيق : Telegram🛍 🎛 •**\n"
            f"**➖ السعر : {price} $ 🏷 •**\n\n"
            f"**➖ أنشأء  : {now.strftime('%H:%M:%S')} 📭•**\n"
            f"**➖ انتهاء : {expiry.strftime('%H:%M:%S')} 📫•**\n"
            f"**🗒 انتظر، قد يستغرق وصول الكود بضع ثوان**"
        )
        
        buttons = [
            [Button.inline("**الحصول على الكود 📩**", data=f"get_code:{i['phone_number']}:{calling_code}:{name}:{price}:{order_id}")],
            [Button.inline("**تغيير الرقم 🔄**", data=f"change_num_{calling_code}_{name}_{price}"), Button.inline("**تغيير الدولة 🌍**", data="buy")],
            [Button.inline("**إلغاء الرقم ❌**", data="main")]
        ]
        await event.edit(text, buttons=buttons)
    
    elif data == "del_account":
        countries = db.get("countries")
        buttons = []
        row = []
        for code in countries:
            calling_code = code['calling_code']
            name = code['name']
            price = code['price']
            if len(row) < 2:
                row.append(Button.inline(text=f"{name} : {price} $", data=f"delacc_{calling_code}_{name}_{price}"))
            else:
                buttons.append(row)
                row = [Button.inline(text=f"{name} : {price} $", data=f"delacc_{calling_code}_{name}_{price}")]
        if row:
            buttons.append(row)
        buttons.append([Button.inline(text="رجوع ↩️", data="admin_panel")])
        await event.edit("- اختر الدولة التي تريد حذف الرقم منها", buttons=buttons)
    
    elif data.startswith("delacc_"):
        calling_code = data.split('_')[1]
        name = data.split('_')[2]
        price = data.split('_')[3]
        accounts = db.get(f"accounts_{calling_code}") if db.exists(f"accounts_{calling_code}") else []
        if accounts == []:
            return await event.answer("- لا توجد أي حسابات في هذه الدولة.", alert=True)
        buttons = []
        for i in accounts:
            buttons.append([Button.inline(text=f"+{i['phone_number']}", data=f"remses_{calling_code}_{i['phone_number']}")])
        buttons.append([Button.inline(text="رجوع ↩️", data="admin_panel")])
        await event.edit(f"- اختر الحساب الذي تريد حذفه من دولة {name}", buttons=buttons)
    
    elif data.startswith("remses_"):
        calling_code = data.split('_')[1]
        phone_number = data.split('_')[2]
        info = db.get(f"accounts_{calling_code}") if db.exists(f"accounts_{calling_code}") else []
        for i in info:
            if i['phone_number'] == phone_number:
                info.remove(i)
                db.set(f"accounts_{calling_code}", info)
                await event.answer("- تم حذف الحساب بنجاح ✅", alert=True)
                break
        await callback(event)
    
    elif data == "add_country":
        async with bot.conversation(user_id) as x:
            await x.send_message("- ارسل الان اسم الدولة التي تريد اضافتها.")
            name = await x.get_response()
            await x.send_message("- ارسل الان رمز النداء الخاص بالدولة ( بدون + ).")
            code = await x.get_response()
            await x.send_message("- ارسل الان سعر الرقم في هذه الدولة.")
            price = await x.get_response()
            try:
                p = float(price.text)
            except:
                return await x.send_message("- ارسل السعر ارقام فقط.")
            countries = db.get("countries")
            countries.append({
                "name": name.text,
                "calling_code": code.text,
                "price": p
            })
            db.set("countries", countries)
            await x.send_message("- تم اضافة الدولة بنجاح ✅")
    
    elif data == "del_country":
        countries = db.get("countries")
        buttons = []
        for i in countries:
            buttons.append([Button.inline(text=f"{i['name']}", data=f"remc_{i['calling_code']}")])
        buttons.append([Button.inline(text="رجوع ↩️", data="admin_panel")])
        await event.edit("- اختر الدولة التي تريد حذفها", buttons=buttons)
    
    elif data.startswith("remc_"):
        code = data.split('_')[1]
        countries = db.get("countries")
        for i in countries:
            if i['calling_code'] == code:
                countries.remove(i)
                db.set("countries", countries)
                db.delete(f"accounts_{code}")
                await event.answer("- تم حذف الدولة بنجاح ✅", alert=True)
                break
        await callback(event)
    
    elif data == "change_price":
        countries = db.get("countries")
        buttons = []
        for i in countries:
            buttons.append([Button.inline(text=f"{i['name']} : {i['price']} $", data=f"chp_{i['calling_code']}")])
        buttons.append([Button.inline(text="رجوع ↩️", data="admin_panel")])
        await event.edit("- اختر الدولة التي تريد تغيير سعرها", buttons=buttons)
    
    elif data.startswith("chp_"):
        code = data.split('_')[1]
        async with bot.conversation(user_id) as x:
            await x.send_message("- ارسل الان السعر الجديد للدولة.")
            price = await x.get_response()
            try:
                p = float(price.text)
            except:
                return await x.send_message("- ارسل السعر ارقام فقط.")
            countries = db.get("countries")
            for i in countries:
                if i['calling_code'] == code:
                    i['price'] = p
                    db.set("countries", countries)
                    await x.send_message("- تم تغيير السعر بنجاح ✅")
                    break
    
    elif data == "add_force":
        async with bot.conversation(user_id) as x:
            await x.send_message("- ارسل الان معرف القناة التي تريد اضافتها للاشتراك الاجباري ( بدون @ ).")
            ch = await x.get_response()
            force = db.get("force")
            force.append(ch.text)
            db.set("force", force)
            await x.send_message("- تم اضافة القناة بنجاح ✅")
    
    elif data == "del_force":
        force = db.get("force")
        buttons = []
        for i in force:
            buttons.append([Button.inline(text=f"@{i}", data=f"remf_{i}")])
        buttons.append([Button.inline(text="رجوع ↩️", data="admin_panel")])
        await event.edit("- اختر القناة التي تريد حذفها من الاشتراك الاجباري", buttons=buttons)
    
    elif data.startswith("remf_"):
        ch = data.split('_')[1]
        force = db.get("force")
        if ch in force:
            force.remove(ch)
            db.set("force", force)
            await event.answer("- تم حذف القناة بنجاح ✅", alert=True)
        await callback(event)
    
    elif data == "add_admin":
        async with bot.conversation(user_id) as x:
            await x.send_message("- ارسل الان ايدي الشخص الذي تريد اضافته ادمن بالبوت")
            name = await x.get_response()
            try:
                aid = int(name.text)
            except:
                return await x.send_message("- ارسل الايدي ارقام فقط")
            admins = db.get("admins")
            admins.append(aid)
            db.set("admins", admins)
            await x.send_message("- تم اضافة العضو ادمن بنجاح ✅")
    
    elif data == "del_admin":
        async with bot.conversation(user_id) as x:
            await x.send_message("- ارسل الان ايدي الادمن الذي تريد حذفه")
            name = await x.get_response()
            try:
                aid = int(name.text)
            except:
                return await x.send_message("- ارسل الايدي ارقام فقط")
            admins = db.get("admins")
            if aid not in admins:
                return await x.send_message("- العضو ليس ادمن بالبوت ❌")
            admins.remove(aid)
            db.set("admins", admins)
            await x.send_message("- تم ازالة العضو من الادمن بنجاح ✅")
    
    elif data == "add_coins":
        async with bot.conversation(user_id) as x:
            await x.send_message(f"- ارسل الان ايدي الشخص الذي تريد اضافة رصيد له.")
            uid_resp = await x.get_response()
            if not db.exists(f"user_{uid_resp.text}"):
                await x.send_message(f"- هذا المستخدم لم ينضم الي البوت بعد.")
                return
            info = db.get(f"user_{uid_resp.text}")
            await x.send_message(f"- المستخدم : {uid_resp.text}\n- رصيده : {info['coins']} $\n\n- ارسل الان عدد الرصيد الذي تريد اضافته للمستخدم")
            count = await x.get_response()
            try:
                info['coins'] += float(count.text)
            except:
                await x.send_message(f"- ارسل عدد الرصيد ارقام او ارقام عشرية فقط.")
                return
            db.set(f"user_{uid_resp.text}", info)
            await x.send_message(f"- تم اضافة الرصيد بنجاح.✅\n\n- رصيده الان : {info['coins']} $")
            await client.send_message(int(uid_resp.text), f"- تم اضافة {count.text}$ الي رصيدك. ✅\n\n- رصيدك الحالي : {info['coins']} $")
    
    elif data == "del_coins":
        async with bot.conversation(user_id) as x:
            await x.send_message(f"- ارسل الان ايدي الشخص الذي تريد خصم رصيد منه.")
            uid_resp = await x.get_response()
            if not db.exists(f"user_{uid_resp.text}"):
                await x.send_message(f"- هذا المستخدم لم ينضم الي البوت بعد.")
                return
            info = db.get(f"user_{uid_resp.text}")
            await x.send_message(f"- المستخدم : {uid_resp.text}\n- رصيده : {info['coins']} $\n\n- ارسل الان عدد الرصيد الذي تريد خصمه من المستخدم")
            count = await x.get_response()
            try:
                info['coins'] -= float(count.text)
            except:
                await x.send_message(f"- ارسل عدد الرصيد ارقام او ارقام عشرية فقط.")
                return
            db.set(f"user_{uid_resp.text}", info)
            await x.send_message(f"- تم خصم الرصيد بنجاح.\n- رصيده الان : {info['coins']} $")
    
    elif data == "ban":
        async with bot.conversation(user_id) as x:
            await x.send_message(f"- ارسل الان ايدي الشخص الذي تريد حظره من استخدام البوت.")
            uid_resp = await x.get_response()
            try:
                i = int(uid_resp.text)
            except:
                await x.send_message(f"- ارسل ايدي المستخدم بشكل صحيح.")
                return
            bans_list = db.get('bad_guys') if db.exists('bad_guys') else []
            if uid_resp.text in bans_list:
                await x.send_message(f"- هذا المستخدم محظور من البوت بالفعل!.")
                return
            bans_list.append(uid_resp.text)
            db.set("bad_guys", bans_list)
            await x.send_message(f"- تم حظر المستخدم من إستخدام البوت.")
    
    elif data == "unban":
        async with bot.conversation(user_id) as x:
            await x.send_message(f"- ارسل الان ايدي الشخص الذي تريد رفع حظره من استخدام البوت.")
            uid_resp = await x.get_response()
            try:
                i = int(uid_resp.text)
            except:
                await x.send_message(f"- ارسل ايدي المستخدم بشكل صحيح.")
                return
            bans_list = db.get('bad_guys') if db.exists('bad_guys') else []
            if uid_resp.text not in bans_list:
                await x.send_message(f"- هذا المستخدم غير محظور من البوت بالفعل!.")
                return
            bans_list.remove(uid_resp.text)
            db.set("bad_guys", bans_list)
            await x.send_message(f"- تم رفع حظر المستخدم من إستخدام البوت.")
    
    elif data == "set_trust_channel":
        async with bot.conversation(user_id) as x:
            await x.send_message(f"- ارسل معرف او رابط قناة اثباتات التسليم.")
            ch = await x.get_response()
            channel = ch.text.replace('https://t.me/', '').replace('@', '').replace(" ", "")
            try:
                await client.send_message(channel, "- تم تفعيل قناة اثباتات التسليم بنجاح ✅")
            except:
                await x.send_message("- حدث خطأ ❌، تأكد من رفع البوت ادمن في قناتك مع صلاحية ارسال الرسائل")
                return
            await x.send_message("- تم تفعيل قناة اثباتات التسليم بنجاح ✅")
            db.set("trust_channel", channel)

    elif data == "show_trust_channel":
        if db.exists("trust_channel"):
            await event.answer(f"قناة الاثباتات: @{db.get('trust_channel')}", alert=True)
        else:
            await event.answer("لم يتم تعيين قناة اثباتات بعد.", alert=True)

# ============ تشغيل البوت ============
print("=" * 50)
print("✓ تم تشغيل البوت بنجاح!")
print(f"✓ ايدي المالك: {admin}")
print(f"✓ البوت يعمل الآن...")
print("=" * 50)
#mars 
#mars 
client.run_until_disconnected()

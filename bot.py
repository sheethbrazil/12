# bot.py (ALL-IN-ONE)
# discord.py 2.x
# pip install -U discord.py

import os
import re
import json
import asyncio
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

import discord
from discord.ext import commands, tasks


# =========================
# CONFIG (IDs)
# =========================
TOKEN = os.getenv("TOKEN", "")

# Panel (رسالة ثابتة)
PANEL_CHANNEL_ID = 1471983685703176376

# Welcome
WELCOME_CHANNEL_ID = 1429240464720134288
CHAT_CHANNEL_ID = 1471529008100282519
RULES_CHANNEL_ID = 1429240462014943243
SUPPORT_CHANNEL_ID = 1468769718029779146

# Applications
APPLICATIONS_CHANNEL_ID = 1471981262351634474
STAFF_ROLE_ID = 1471958610526343188
KICK_ROLE_ID  = 1429240279948595292

# Moderation punish
PUNISH_CHANNEL_ID = 1472845204666056774

# Temp voice
CREATE_VOICE_CHANNEL_ID = 1442900051243307170

# Colors
EMBED_COLOR = 0xF1C95E  # #f1c95e

# Images (اختياري)
TURKI_IMAGE_URL = ""      # صورة تركي (thumbnail)
PANEL_BANNER_URL = ""     # صورة كبيرة داخل البانل (اختياري)

# Emojis
WELCOME_EMOJI = str(discord.PartialEmoji(name="e", id=1458212400678440992))
EMOJI_OK = WELCOME_EMOJI
EMOJI_BACK = str(discord.PartialEmoji(name="e", id=1458216812755030261))

# Social links
LINK_TIKTOK = "https://www.tiktok.com/@turkixg0?is_from_webapp=1&sender_device=pc"
LINK_WHATSAPP = "https://whatsapp.com/channel/0029VbBbXRz5fM5bQJk4fR2i"
LINK_INSTAGRAM = "https://www.instagram.com/turkixg1_b7?igsh=Y3ZlazN4a3B4eG40"
LINK_TWITTER = "https://x.com/turki_m18"
LINK_KICK = "https://kick.com/turkixg1-b7"

# Custom emojis for social
EMOJI_TIKTOK = "<:tiktok:1471977399083077672>"
EMOJI_INSTA  = "<:instagram:1471977324059689062>"
EMOJI_TWIT   = "<:twitter:1471977160884355145>"
EMOJI_WA     = "<:whatsapp:1471977202642845726>"
EMOJI_KICK   = "<:kick:1471977584433823934>"


# =========================
# TEXTS
# =========================
PANEL_TITLE = "TurkixG1 Community"
PANEL_TEXT = (
    "مرحبًا بك 👋\n\n"
    "اختر من الأزرار بالأسفل لعرض القوانين، معلومات السيرفر، السوشال ميديا، أو التقديم.\n\n"
    "⚠️ ممنوع منشن تركي أو أي ستريمر/صانع محتوى."
)

SERVER_RULES_TEXT = (
    "**📜 قوانين السيرفر**\n\n"
    "احترام جميع الأعضاء والآراء\n"
    "يمنع النشر بأي شكل من الأشكال (سيرفرات/قنوات/حسابات...)\n"
    "يمنع السب والتحريض على المشاكل والمظاهرات\n"
    "يمنع مضايقة الآخرين حتى لو كان مزاحًا\n"
    "يمنع استخدام (البلوقين) منعًا باتًا وعقوبته الحظر\n"
    "يمنع نشر التحذيرات أو محتوى تذاكر الدعم\n"
    "عدم إزعاج الإدارة إلا للضرورة\n"
    "يمنع المواضيع الخارجة عن حدود الآداب العامة\n"
    "يمنع طلب الرتب أو التلميح لذلك\n"
    "يمنع طلب المال أو أي شيء مماثل\n"
    "يمنع التطرق للمواضيع السياسية/الدينية/العرقية/العنصرية\n"
    "يمنع وضع صورة أو اسم مخل بآداب وعادات مجتمعنا\n"
    "يمنع الحرق (إلا البثوث)\n"
    "لكل شات وظيفة مخصصة — يمنع استخدامه بخلاف وظيفته\n"
    "يمنع إعطاء حسابك لأشخاص آخرين\n"
    "يمنع البيع والشراء والترويج بجميع أنواعه\n"
    "يمنع السبام بكل أشكاله\n\n"
    "**ممنوع** تمنشن تركي أو أي ستريمر/صانع محتوى\n"
    "يمنع تشفير السب والإهانات بأي شكل\n"
    "يمنع التدخل بالقرارات الإدارية أو التقليل منها\n"
    "عدم انتحال شخصية إداري/ستريمر/رتبة شرفية\n\n"
    "**ملاحظات**\n"
    f"إذا كانت لديك شكوى أو مشكلة توجه إلى <#{SUPPORT_CHANNEL_ID}> واطلب المساعدة\n"
    "لسنا مسؤولين عن المشكلات الخارجية الآتية من سيرفرات أخرى\n"
    "لسنا مسؤولين عن الأشخاص الذين لم يطلعوا على القوانين"
)

PUBLIC_CHAT_RULES_TEXT = (
    "**🗨️ قوانين الشات العام**\n\n"
    "الحد المسموح للإيموجيات 15 فقط\n"
    "الحد المسموح للمنشن 10 فقط\n"
    "الحد المسموح بالحرف 350 وبعدها يحذفها البوت\n"
    "الحد المسموح للصور حسب حد ديسكورد الطبيعي\n"
    "مواضيع الحب ممنوعة بأي شكل\n"
    "يمنع منشن الإدارة العليا\n"
    "يمنع التحدث بغير العربية والإنجليزية أو بلغة غير مفهومة\n"
    "يمنع فتح المواضيع المشكوك فيها (دينية/عرقية...)\n"
    "يمنع تشويه منظر الشات بأي شكل\n"
    "يمنع قول (أهينك) أو مشابه\n"
    "ممنوع انتحال شغل الإدارة أو إصدار أوامر بدل الإدارة"
)

EVENT_CHAT_RULES_TEXT = (
    "**🎉 قوانين شات الفعاليات**\n\n"
    "عدم الاحتجاج أو المظاهرات بجميع أشكالها\n"
    "عدم التحالف بجميع أشكاله\n"
    "يمنع الكراهية بجميع أشكالها\n"
    "يمنع الحقد الطويل (اللعبة للمرح فقط)\n"
    "يمنع التخريب والغش واستغلال الثغرات\n"
    "تم حذف تفاصيل/أسماء ألعاب (حسب طلبك)"
)

NEW_TEXT = (
    "🍀 **New (بداية لك في السيرفر)**\n\n"
    "هنا تتعرف على أقسام السيرفر والأنظمة والقوانين.\n\n"
    "✅ عندك مشكلة / استفسار / تقديم شكوى / فتح كلان؟\n"
    f"تفضل اذهب إلى <#{SUPPORT_CHANNEL_ID}>، وسيكون معك فريق الإدارة.\n\n"
    "رحلة سعيدة يا أسطور 💛"
)

SOCIAL_TEXT = (
    "🌐 **وسائل التواصل الاجتماعي**\n\n"
    f"{EMOJI_KICK} **[Kick]({LINK_KICK})**\n"
    f"{EMOJI_TWIT} **[Twitter (X)]({LINK_TWITTER})**\n"
    f"{EMOJI_INSTA} **[Instagram]({LINK_INSTAGRAM})**\n"
    f"{EMOJI_WA} **[WhatsApp]({LINK_WHATSAPP})**\n"
    f"{EMOJI_TIKTOK} **[TikTok]({LINK_TIKTOK})**\n"
)

APPLY_TEXT = (
    "📝 **التقديمات**\n\n"
    "اختر نوع التقديم:\n"
    "- **Staff Apply** (إدارة السيرفر)\n"
    "- **Kick Apply** (كيك ستاف)\n\n"
    "**ملاحظات**\n"
    "اختار الرتبة التي تريد التقديم لها، ونتمنى تجاوب بكل مصداقية.\n"
    "عند القبول سيتم إخبارك، وعند عدم القبول قد لا يتم التواصل لكثرة التقديمات.\n"
    "ممنوع طلب القبول من الإدارة."
)

STAFF_TERMS = (
    "🛡️ **استبيان | التقديم على الإدارة**\n\n"
    "تفاعلك كتابياً وصوتياً بشكل جيد، وتفاعلك المستمر في الشات\n"
    "سجلك خالي من المشاكل\n\n"
    "ملاحظات:\n"
    "في حال انقبلت بتجي لك الرتبة\n"
    "في حال رفضك ما بتجي الرتبة ولا يتم إخبارك\n"
    "يمنع طلب القبول من الإدارة\n"
    "تقدر تعيد التقديم لاحقًا\n"
    "لفل 30 كتابياً يرفع نسبة قبولك"
)

KICK_TERMS = (
    "🎮 **استبيان | التقديم على كيك ستاف**\n\n"
    "تفاعلك كتابياً بشكل جيد، وتفاعلك المستمر في شات كيك\n"
    "سجلك خالي من المشاكل\n\n"
    "ملاحظات:\n"
    "في حال انقبلت بتجي لك الرتبة\n"
    "في حال رفضك ما بتجي الرتبة ولا يتم إخبارك\n"
    "يمنع طلب القبول من الإدارة\n"
    "تقدر تعيد التقديم لاحقًا\n"
    "لفل 20 كتابياً يرفع نسبة قبولك"
)

DM_ACCEPT_STAFF = (
    "🎉 مبروك!\n"
    "تم **قبولك كإداري** في سيرفر **TurkixG1 Community** 🛡️\n\n"
    "نورت فريق الإدارة 💛\n"
    "التزم بالقوانين وتعاون مع الفريق لخدمة الأعضاء بأفضل شكل."
)

DM_ACCEPT_KICK = (
    "🎉 مبروك!\n"
    "تم **قبولك كـ Kick Staff** في سيرفر **TurkixG1 Community** 🎮\n\n"
    "نورت الفريق 💛\n"
    "التزم بالقوانين وتعاون مع الإدارة."
)

DM_DENY = (
    "شكرًا لتقديمك في **TurkixG1 Community** 💛\n\n"
    "بعد مراجعة طلبك، نعتذر لأنه **لم يتم قبولك هذه المرة**.\n"
    "هذا لا يعني أنك غير مناسب، لكن بسبب كثرة التقديمات والمفاضلة.\n\n"
    "تقدر تعيد التقديم لاحقًا وبالتوفيق 🌟"
)

DM_WARN = "⚠️ تم حذف رسالتك لاحتوائها على كلمات مخالفة للقوانين. الرجاء الالتزام."
DM_BAN_SECOND = "لقد تم تبنيدك بسبب خرق القوانين للمره الثانية"

# =========================
# AUTO REPLIES (all channels)
# =========================
AUTO_REPLIES = [
    ({"brb", "برب"}, f"تروح وترجع بالسلامة، موفق/ه {EMOJI_OK}"),
    ({"السلام عليكم", "السلام عليكم ورحمة الله وبركاته", "سلام"}, f"وعليكم السلام ورحمة الله وبركاته {EMOJI_OK}"),
    ({"باك", "back"}, f"ولكم باك {EMOJI_BACK}"),
]

# =========================
# BAD WORDS
# =========================
BANNED_WORDS = [
    "كس امك", "قحبة", "فقحتك", "حمار", "حيوان", "كس ابوك", "نيك", "نيقا",
    "يخرب بيتك", "زب", "زق", "بول", "سمبول", "يلعنك", "fuck", "fuck you", "كلب"
]


# =========================
# Utils
# =========================
STATE_FILE = "state.json"

def utcnow() -> datetime:
    return datetime.now(timezone.utc)

def normalize(s: str) -> str:
    s = s.lower().strip()
    s = re.sub(r"\s+", " ", s)
    return s

def contains_bad(s: str) -> bool:
    t = normalize(s)
    return any(w in t for w in BANNED_WORDS)

async def safe_dm(user: discord.abc.User, text: str):
    try:
        await user.send(text)
    except discord.Forbidden:
        pass

async def safe_delete(msg: discord.Message):
    try:
        await msg.delete()
    except (discord.Forbidden, discord.NotFound):
        pass

def load_state():
    if not os.path.exists(STATE_FILE):
        return {"warn": {}, "had_mute": [], "muted_until": {}}
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {"warn": {}, "had_mute": [], "muted_until": {}}

def save_state(state):
    try:
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

# =========================
# In-memory state
# =========================
state = load_state()
warn_count: dict[int, int] = {int(k): int(v) for k, v in state.get("warn", {}).items()}
had_mute_before: set[int] = set(int(x) for x in state.get("had_mute", []))
muted_until: dict[int, datetime] = {}
for k, v in state.get("muted_until", {}).items():
    try:
        muted_until[int(k)] = datetime.fromisoformat(v)
    except Exception:
        pass

# Temp voice rooms: voice_id -> room data (not persisted)
@dataclass
class TempRoom:
    voice_id: int
    text_id: int
    owner_id: int

temp_rooms: dict[int, TempRoom] = {}


# =========================
# Bot setup
# =========================
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)


# =========================
# Embeds
# =========================
def panel_embed() -> discord.Embed:
    e = discord.Embed(title=PANEL_TITLE, description=PANEL_TEXT, color=EMBED_COLOR)
    if TURKI_IMAGE_URL:
        e.set_thumbnail(url=TURKI_IMAGE_URL)
    if PANEL_BANNER_URL:
        e.set_image(url=PANEL_BANNER_URL)
    return e

def basic_embed(title: str, desc: str) -> discord.Embed:
    e = discord.Embed(title=title, description=desc, color=EMBED_COLOR)
    if TURKI_IMAGE_URL:
        e.set_thumbnail(url=TURKI_IMAGE_URL)
    return e


# =========================
# PANEL VIEWS (Ephemeral navigation)
# =========================
class PanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Server Rules", style=discord.ButtonStyle.danger, emoji="📜", custom_id="panel_rules", row=0)
    async def rules(self, interaction: discord.Interaction, _):
        await interaction.response.send_message(
            embed=basic_embed("📜 Server Rules", SERVER_RULES_TEXT),
            view=RulesSubView(),
            ephemeral=True
        )

    @discord.ui.button(label="Read Information", style=discord.ButtonStyle.primary, emoji="🗺️", custom_id="panel_info", row=0)
    async def info(self, interaction: discord.Interaction, _):
        await interaction.response.send_message(
            embed=basic_embed("🗺️ Read Information", "اختر زر من الأزرار لعرض المحتوى ✅"),
            ephemeral=True
        )

    @discord.ui.button(label="Social Media", style=discord.ButtonStyle.secondary, emoji="🌐", custom_id="panel_social", row=0)
    async def social(self, interaction: discord.Interaction, _):
        await interaction.response.send_message(
            embed=basic_embed("🌐 Social Media", SOCIAL_TEXT),
            ephemeral=True
        )

    @discord.ui.button(label="New?", style=discord.ButtonStyle.secondary, emoji="🍀", custom_id="panel_new", row=1)
    async def new(self, interaction: discord.Interaction, _):
        await interaction.response.send_message(
            embed=basic_embed("🍀 New?", NEW_TEXT),
            ephemeral=True
        )

    @discord.ui.button(label="Apply", style=discord.ButtonStyle.success, emoji="📝", custom_id="panel_apply", row=1)
    async def apply(self, interaction: discord.Interaction, _):
        await interaction.response.send_message(
            embed=basic_embed("📝 Apply", APPLY_TEXT),
            view=ApplyChooseView(),
            ephemeral=True
        )

class RulesSubView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Public Chat Rules", style=discord.ButtonStyle.secondary, custom_id="rules_public", row=0)
    async def public(self, interaction: discord.Interaction, _):
        await interaction.response.edit_message(
            embed=basic_embed("🗨️ Public Chat Rules", PUBLIC_CHAT_RULES_TEXT),
            view=RulesBackView()
        )

    @discord.ui.button(label="Event Chat Rules", style=discord.ButtonStyle.secondary, custom_id="rules_event", row=0)
    async def event(self, interaction: discord.Interaction, _):
        await interaction.response.edit_message(
            embed=basic_embed("🎉 Event Chat Rules", EVENT_CHAT_RULES_TEXT),
            view=RulesBackView()
        )

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️", custom_id="rules_back", row=1)
    async def back(self, interaction: discord.Interaction, _):
        await interaction.response.edit_message(
            embed=basic_embed("📜 Server Rules", SERVER_RULES_TEXT),
            view=RulesSubView()
        )

class RulesBackView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️", custom_id="rules_back2")
    async def back(self, interaction: discord.Interaction, _):
        await interaction.response.edit_message(
            embed=basic_embed("📜 Server Rules", SERVER_RULES_TEXT),
            view=RulesSubView()
        )

class ApplyChooseView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Staff Apply", style=discord.ButtonStyle.secondary, custom_id="apply_staff", row=0)
    async def staff(self, interaction: discord.Interaction, _):
        await interaction.response.edit_message(
            embed=basic_embed("🛡️ Staff Apply", STAFF_TERMS),
            view=TermsView(app_type="staff")
        )

    @discord.ui.button(label="Kick Apply", style=discord.ButtonStyle.secondary, custom_id="apply_kick", row=0)
    async def kick(self, interaction: discord.Interaction, _):
        await interaction.response.edit_message(
            embed=basic_embed("🎮 Kick Apply", KICK_TERMS),
            view=TermsView(app_type="kick")
        )

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️", custom_id="apply_back", row=1)
    async def back(self, interaction: discord.Interaction, _):
        await interaction.response.edit_message(
            embed=basic_embed("📝 Apply", APPLY_TEXT),
            view=ApplyChooseView()
        )

class TermsView(discord.ui.View):
    def __init__(self, app_type: str):
        super().__init__(timeout=None)
        self.app_type = app_type

    @discord.ui.button(label="I have read and agree to the terms", style=discord.ButtonStyle.secondary, emoji="📄", custom_id="terms_agree", row=0)
    async def agree(self, interaction: discord.Interaction, _):
        if self.app_type == "staff":
            await interaction.response.send_modal(StaffModal())
        else:
            await interaction.response.send_modal(KickModal())

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️", custom_id="terms_back", row=1)
    async def back(self, interaction: discord.Interaction, _):
        await interaction.response.edit_message(
            embed=basic_embed("📝 Apply", APPLY_TEXT),
            view=ApplyChooseView()
        )


# =========================
# Application Modals + Review
# =========================
class StaffModal(discord.ui.Modal, title="Server Staff Application"):
    app_type = discord.ui.TextInput(label="نوع التقديم", default="إدارة السيرفر", max_length=40)
    name = discord.ui.TextInput(label="Name", placeholder="Enter your name", max_length=60)
    age = discord.ui.TextInput(label="Age", placeholder="Enter your age", max_length=3)
    duration = discord.ui.TextInput(label="Duration of your interaction?", placeholder="مثال: 6 أشهر", max_length=60)
    mic = discord.ui.TextInput(label="Do you have interactivity via microphone?", placeholder="Yes / No", max_length=10)
    past_staff = discord.ui.TextInput(
        label="Write names of servers that you was staff on",
        placeholder="(optional)",
        style=discord.TextStyle.paragraph,
        required=False,
        max_length=400
    )

    async def on_submit(self, interaction: discord.Interaction):
        data = {
            "نوع التقديم": self.app_type.value,
            "Name": self.name.value,
            "Age": self.age.value,
            "Duration": self.duration.value,
            "Mic": self.mic.value,
            "Past staff servers": self.past_staff.value if self.past_staff.value else "—",
        }
        await submit_application(interaction, "staff", data)

class KickModal(discord.ui.Modal, title="Kick Staff Application"):
    app_type = discord.ui.TextInput(label="نوع التقديم", default="كيك ستاف", max_length=40)
    name_age = discord.ui.TextInput(label="Name & Age?", placeholder="Enter your name and age", max_length=80)
    how_know = discord.ui.TextInput(label="How did you know TurkixG1?", style=discord.TextStyle.paragraph, max_length=300)
    kick_knowledge = discord.ui.TextInput(label="What is your knowledge of Kick?", placeholder="Excellent / Medium", max_length=80)
    duration = discord.ui.TextInput(label="Duration of your interaction?", placeholder="مثال: 3 أشهر", max_length=60)
    admin_exp = discord.ui.TextInput(
        label="Do you have experience in administration?",
        placeholder="(optional)",
        style=discord.TextStyle.paragraph,
        required=False,
        max_length=400
    )

    async def on_submit(self, interaction: discord.Interaction):
        data = {
            "نوع التقديم": self.app_type.value,
            "Name/Age": self.name_age.value,
            "How did you know": self.how_know.value,
            "Kick knowledge": self.kick_knowledge.value,
            "Duration": self.duration.value,
            "Admin experience": self.admin_exp.value if self.admin_exp.value else "—",
        }
        await submit_application(interaction, "kick", data)

class ReviewView(discord.ui.View):
    def __init__(self, applicant_id: int, app_type: str):
        super().__init__(timeout=None)
        self.applicant_id = applicant_id
        self.app_type = app_type

    @discord.ui.button(label="قبول", style=discord.ButtonStyle.success, emoji="✅", custom_id="review_accept")
    async def accept(self, interaction: discord.Interaction, _):
        await handle_review(interaction, accept=True, applicant_id=self.applicant_id, app_type=self.app_type)

    @discord.ui.button(label="رفض", style=discord.ButtonStyle.danger, emoji="❌", custom_id="review_deny")
    async def deny(self, interaction: discord.Interaction, _):
        await handle_review(interaction, accept=False, applicant_id=self.applicant_id, app_type=self.app_type)

async def submit_application(interaction: discord.Interaction, app_type: str, data: dict):
    await interaction.response.send_message("✅ تم استلام طلبك، بالتوفيق!", ephemeral=True)

    ch = interaction.client.get_channel(APPLICATIONS_CHANNEL_ID)
    if not isinstance(ch, discord.TextChannel):
        return

    desc = "\n".join([f"**{k}:** {v}" for k, v in data.items()])
    e = discord.Embed(title="📩 طلب جديد", description=desc, color=EMBED_COLOR)
    e.add_field(name="المتقدم", value=f"{interaction.user.mention} (`{interaction.user.id}`)", inline=False)

    await ch.send(embed=e, view=ReviewView(applicant_id=interaction.user.id, app_type=app_type))

async def handle_review(interaction: discord.Interaction, accept: bool, applicant_id: int, app_type: str):
    guild = interaction.guild
    if not guild:
        return await interaction.response.send_message("❌ ما قدرت أحدد السيرفر.", ephemeral=True)

    member = guild.get_member(applicant_id)
    if not member:
        return await interaction.response.send_message("❌ العضو غير موجود في السيرفر.", ephemeral=True)

    if accept:
        role_id = STAFF_ROLE_ID if app_type == "staff" else KICK_ROLE_ID
        role = guild.get_role(role_id)
        if role:
            try:
                await member.add_roles(role, reason=f"Accepted application: {app_type}")
            except discord.Forbidden:
                pass

        await safe_dm(member, DM_ACCEPT_STAFF if app_type == "staff" else DM_ACCEPT_KICK)

        # update message
        if interaction.message and interaction.message.embeds:
            base = interaction.message.embeds[0]
            e2 = discord.Embed.from_dict(base.to_dict())
            e2.add_field(name="✅ القرار", value=f"تم القبول بواسطة {interaction.user.mention}", inline=False)
            await interaction.response.edit_message(embed=e2, view=None)
        else:
            await interaction.response.send_message("✅ تم القبول.", ephemeral=True)
    else:
        await safe_dm(member, DM_DENY)
        if interaction.message and interaction.message.embeds:
            base = interaction.message.embeds[0]
            e2 = discord.Embed.from_dict(base.to_dict())
            e2.add_field(name="❌ القرار", value=f"تم الرفض بواسطة {interaction.user.mention}", inline=False)
            await interaction.response.edit_message(embed=e2, view=None)
        else:
            await interaction.response.send_message("❌ تم الرفض.", ephemeral=True)


# =========================
# Welcome
# =========================
@bot.event
async def on_member_join(member: discord.Member):
    ch = member.guild.get_channel(WELCOME_CHANNEL_ID)
    if not isinstance(ch, discord.TextChannel):
        return

    e = discord.Embed(title="👋 Welcome!", color=EMBED_COLOR)
    e.description = (
        f"Welcome {member.mention}!\n\n"
        f"💬 **Say Hi in** <#{CHAT_CHANNEL_ID}>\n"
        f"📜 **Check Rules** <#{RULES_CHANNEL_ID}>\n"
        f"🛠️ **Support in** <#{SUPPORT_CHANNEL_ID}>\n\n"
        f"{WELCOME_EMOJI} **استمتع معنا**\n\n"
        f"Member #{member.guild.member_count}"
    )
    e.set_thumbnail(url=member.display_avatar.url)
    await ch.send(embed=e)


# =========================
# Panel Upsert (send once)
# =========================
async def upsert_panel_message():
    ch = bot.get_channel(PANEL_CHANNEL_ID)
    if not isinstance(ch, discord.TextChannel):
        return

    async for msg in ch.history(limit=50):
        if msg.author == bot.user and msg.embeds:
            await msg.edit(embed=panel_embed(), view=PanelView())
            return
    await ch.send(embed=panel_embed(), view=PanelView())


# =========================
# Moderation: Muted role + permissions
# =========================
async def ensure_muted_role(guild: discord.Guild) -> discord.Role:
    role = discord.utils.get(guild.roles, name="Muted")
    if role:
        return role
    return await guild.create_role(name="Muted", reason="Auto-created muted role")

async def apply_muted_permissions(guild: discord.Guild, muted_role: discord.Role):
    punish = guild.get_channel(PUNISH_CHANNEL_ID)

    for ch in guild.channels:
        try:
            if punish and ch.id == punish.id:
                await ch.set_permissions(
                    muted_role,
                    view_channel=True,
                    send_messages=True,
                    read_message_history=True,
                    connect=False,
                    speak=False,
                )
            else:
                await ch.set_permissions(
                    muted_role,
                    view_channel=False,
                    send_messages=False,
                    read_message_history=False,
                    connect=False,
                    speak=False,
                )
        except discord.Forbidden:
            continue

async def mute_24h(member: discord.Member):
    role = await ensure_muted_role(member.guild)
    await apply_muted_permissions(member.guild, role)

    try:
        await member.add_roles(role, reason="Auto mute after 3 violations")
    except discord.Forbidden:
        return

    muted_until[member.id] = utcnow() + timedelta(hours=24)

    # persist
    state["muted_until"] = {str(k): v.isoformat() for k, v in muted_until.items()}
    save_state(state)

    punish = member.guild.get_channel(PUNISH_CHANNEL_ID)
    if isinstance(punish, discord.TextChannel):
        await punish.send(f"{role.mention}\n**أنت مبند بسبب خرقك للقوانين**")

async def unmute_if_expired(guild: discord.Guild, user_id: int):
    member = guild.get_member(user_id)
    if not member:
        return
    role = discord.utils.get(guild.roles, name="Muted")
    if role and role in member.roles:
        try:
            await member.remove_roles(role, reason="Mute expired")
        except discord.Forbidden:
            pass


@tasks.loop(seconds=30)
async def mute_watcher():
    now = utcnow()
    expired = [uid for uid, until in muted_until.items() if now >= until]
    if not expired:
        return

    for uid in expired:
        for g in bot.guilds:
            await unmute_if_expired(g, uid)

        muted_until.pop(uid, None)
        warn_count.pop(uid, None)
        had_mute_before.add(uid)

    # persist
    state["warn"] = {str(k): v for k, v in warn_count.items()}
    state["had_mute"] = [int(x) for x in had_mute_before]
    state["muted_until"] = {str(k): v.isoformat() for k, v in muted_until.items()}
    save_state(state)


# =========================
# Temp Voice + Dashboard (controls in text channel)
# =========================
async def create_temp_room(member: discord.Member, create_vc: discord.VoiceChannel) -> TempRoom:
    guild = member.guild
    category = create_vc.category

    overwrites_voice = {
        guild.default_role: discord.PermissionOverwrite(view_channel=True, connect=True),
        member: discord.PermissionOverwrite(view_channel=True, connect=True, speak=True, manage_channels=True, move_members=True),
    }
    voice = await guild.create_voice_channel(
        name=f"Room | {member.display_name}",
        category=category,
        overwrites=overwrites_voice,
        reason="Temp voice created",
    )

    # قناة نصية للتحكم (أفضل من DM)
    overwrites_text = {
        guild.default_role: discord.PermissionOverwrite(view_channel=False),
        member: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
    }
    text = await guild.create_text_channel(
        name=f"room-control-{member.display_name}".lower().replace(" ", "-"),
        category=category,
        overwrites=overwrites_text,
        reason="Temp control channel",
        topic=f"tempvoice owner={member.id} voice={voice.id}"
    )

    # move user
    try:
        await member.move_to(voice, reason="Move to temp room")
    except discord.Forbidden:
        pass

    tr = TempRoom(voice_id=voice.id, text_id=text.id, owner_id=member.id)
    temp_rooms[voice.id] = tr
    return tr

async def delete_temp_room(guild: discord.Guild, voice_id: int):
    tr = temp_rooms.get(voice_id)
    if not tr:
        return

    vch = guild.get_channel(tr.voice_id)
    tch = guild.get_channel(tr.text_id)

    if isinstance(vch, discord.VoiceChannel):
        try:
            await vch.delete(reason="Temp room deleted")
        except discord.Forbidden:
            pass
    if isinstance(tch, discord.TextChannel):
        try:
            await tch.delete(reason="Temp control deleted")
        except discord.Forbidden:
            pass

    temp_rooms.pop(voice_id, None)

def owner_of(voice_id: int) -> int | None:
    tr = temp_rooms.get(voice_id)
    return tr.owner_id if tr else None

class VoiceDashboardView(discord.ui.View):
    def __init__(self, voice_id: int):
        super().__init__(timeout=None)
        self.voice_id = voice_id

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if not interaction.guild:
            return False
        ow = owner_of(self.voice_id)
        if ow is None or interaction.user.id != ow:
            await interaction.response.send_message("هذا الداشبورد خاص بصاحب الروم.", ephemeral=True)
            return False
        return True

    def vch(self, guild: discord.Guild):
        ch = guild.get_channel(self.voice_id)
        return ch if isinstance(ch, discord.VoiceChannel) else None

    # ===== Row 0 (نفس الصورة) =====
    @discord.ui.button(label="تغيير اسم", style=discord.ButtonStyle.secondary, row=0, custom_id="vd_rename")
    async def rename(self, interaction: discord.Interaction, _):
        await interaction.response.send_modal(RenameModal(self.voice_id))

    @discord.ui.button(label="عدد الأعضاء", style=discord.ButtonStyle.secondary, row=0, custom_id="vd_limit")
    async def limit(self, interaction: discord.Interaction, _):
        await interaction.response.send_modal(LimitModal(self.voice_id))

    @discord.ui.button(label="الخصوصية", style=discord.ButtonStyle.secondary, row=0, custom_id="vd_privacy")
    async def privacy(self, interaction: discord.Interaction, _):
        v = self.vch(interaction.guild)
        if not v:
            return await interaction.response.send_message("الروم غير موجود.", ephemeral=True)
        base = interaction.guild.default_role
        ow = v.overwrites_for(base)
        current = ow.connect if ow.connect is not None else True
        ow.connect = not current
        try:
            await v.set_permissions(base, overwrite=ow)
            await interaction.response.send_message("✅ تم تغيير خصوصية القناة.", ephemeral=True)
        except discord.Forbidden:
            await interaction.response.send_message("❌ ما عندي صلاحية.", ephemeral=True)

    @discord.ui.button(label="الثقة", style=discord.ButtonStyle.success, row=0, custom_id="vd_trust")
    async def trust(self, interaction: discord.Interaction, _):
        await interaction.response.send_modal(MemberPermModal(self.voice_id, mode="trust"))

    @discord.ui.button(label="عدم الثقة", style=discord.ButtonStyle.danger, row=0, custom_id="vd_untrust")
    async def untrust(self, interaction: discord.Interaction, _):
        await interaction.response.send_modal(MemberPermModal(self.voice_id, mode="untrust"))

    # ===== Row 1 =====
    @discord.ui.button(label="دعوة", style=discord.ButtonStyle.secondary, row=1, custom_id="vd_invite")
    async def invite(self, interaction: discord.Interaction, _):
        v = self.vch(interaction.guild)
        if not v:
            return await interaction.response.send_message("الروم غير موجود.", ephemeral=True)
        try:
            inv = await v.create_invite(max_uses=1, unique=True)
            await interaction.response.send_message(f"📩 رابط الدعوة: {inv.url}", ephemeral=True)
        except discord.Forbidden:
            await interaction.response.send_message("❌ ما عندي صلاحية.", ephemeral=True)

    @discord.ui.button(label="طرد", style=discord.ButtonStyle.secondary, row=1, custom_id="vd_kick")
    async def kick(self, interaction: discord.Interaction, _):
        await interaction.response.send_modal(KickFromVoiceModal(self.voice_id))

    @discord.ui.button(label="تغيير منطقة", style=discord.ButtonStyle.secondary, row=1, custom_id="vd_region")
    async def region(self, interaction: discord.Interaction, _):
        await interaction.response.send_modal(RegionModal(self.voice_id))

    @discord.ui.button(label="حظر", style=discord.ButtonStyle.danger, row=1, custom_id="vd_ban")
    async def ban(self, interaction: discord.Interaction, _):
        await interaction.response.send_modal(MemberPermModal(self.voice_id, mode="ban"))

    @discord.ui.button(label="رفع الحظر", style=discord.ButtonStyle.success, row=1, custom_id="vd_unban")
    async def unban(self, interaction: discord.Interaction, _):
        await interaction.response.send_modal(MemberPermModal(self.voice_id, mode="unban"))

    # ===== Row 2 =====
    @discord.ui.button(label="أخذ الملكية", style=discord.ButtonStyle.secondary, row=2, custom_id="vd_take")
    async def take(self, interaction: discord.Interaction, _):
        tr = temp_rooms.get(self.voice_id)
        if tr:
            tr.owner_id = interaction.user.id
        await interaction.response.send_message("👑 أنت الآن صاحب الروم.", ephemeral=True)

    @discord.ui.button(label="نقل ملكية", style=discord.ButtonStyle.secondary, row=2, custom_id="vd_transfer")
    async def transfer(self, interaction: discord.Interaction, _):
        await interaction.response.send_modal(TransferOwnerModal(self.voice_id))

    @discord.ui.button(label="إلغاء", style=discord.ButtonStyle.danger, row=2, custom_id="vd_delete")
    async def delete(self, interaction: discord.Interaction, _):
        await interaction.response.send_message("🗑️ تم حذف الروم.", ephemeral=True)
        await delete_temp_room(interaction.guild, self.voice_id)

class RenameModal(discord.ui.Modal, title="تغيير اسم الروم"):
    new_name = discord.ui.TextInput(label="الاسم الجديد", max_length=100)
    def __init__(self, voice_id: int):
        super().__init__()
        self.voice_id = voice_id
    async def on_submit(self, interaction: discord.Interaction):
        v = interaction.guild.get_channel(self.voice_id)
        if not isinstance(v, discord.VoiceChannel):
            return await interaction.response.send_message("الروم غير موجود.", ephemeral=True)
        await v.edit(name=self.new_name.value)
        await interaction.response.send_message("✅ تم تغيير الاسم.", ephemeral=True)

class LimitModal(discord.ui.Modal, title="تحديد عدد الأعضاء"):
    limit = discord.ui.TextInput(label="العدد", placeholder="مثال: 5")
    def __init__(self, voice_id: int):
        super().__init__()
        self.voice_id = voice_id
    async def on_submit(self, interaction: discord.Interaction):
        v = interaction.guild.get_channel(self.voice_id)
        if not isinstance(v, discord.VoiceChannel):
            return await interaction.response.send_message("الروم غير موجود.", ephemeral=True)
        try:
            n = int(self.limit.value)
            if n < 0 or n > 99:
                raise ValueError()
        except ValueError:
            return await interaction.response.send_message("اكتب رقم صحيح (0-99).", ephemeral=True)
        await v.edit(user_limit=n)
        await interaction.response.send_message("✅ تم تحديد العدد.", ephemeral=True)

class RegionModal(discord.ui.Modal, title="تغيير منطقة الروم"):
    region = discord.ui.TextInput(label="المنطقة", placeholder="auto / europe / us-central / singapore ...")
    def __init__(self, voice_id: int):
        super().__init__()
        self.voice_id = voice_id
    async def on_submit(self, interaction: discord.Interaction):
        v = interaction.guild.get_channel(self.voice_id)
        if not isinstance(v, discord.VoiceChannel):
            return await interaction.response.send_message("الروم غير موجود.", ephemeral=True)
        val = normalize(self.region.value)
        try:
            await v.edit(rtc_region=None if val in {"auto", "automatic", "none"} else val)
            await interaction.response.send_message("✅ تم تغيير المنطقة.", ephemeral=True)
        except Exception:
            await interaction.response.send_message("❌ تعذر تغيير المنطقة (قد تكون قيمة غير مدعومة).", ephemeral=True)

class MemberPermModal(discord.ui.Modal, title="إعدادات عضو"):
    user_id = discord.ui.TextInput(label="ID العضو")
    def __init__(self, voice_id: int, mode: str):
        super().__init__()
        self.voice_id = voice_id
        self.mode = mode  # trust/untrust/ban/unban
    async def on_submit(self, interaction: discord.Interaction):
        v = interaction.guild.get_channel(self.voice_id)
        if not isinstance(v, discord.VoiceChannel):
            return await interaction.response.send_message("الروم غير موجود.", ephemeral=True)
        try:
            uid = int(self.user_id.value.strip())
        except ValueError:
            return await interaction.response.send_message("ID غير صحيح.", ephemeral=True)
        member = interaction.guild.get_member(uid)
        if not member:
            return await interaction.response.send_message("العضو غير موجود.", ephemeral=True)

        ow = v.overwrites_for(member)

        if self.mode == "trust":
            ow.view_channel = True
            ow.connect = True
        elif self.mode == "untrust":
            ow.view_channel = None
            ow.connect = None
        elif self.mode == "ban":
            ow.view_channel = True
            ow.connect = False
            if member.voice and member.voice.channel and member.voice.channel.id == v.id:
                try:
                    await member.move_to(None)
                except discord.Forbidden:
                    pass
        elif self.mode == "unban":
            ow.view_channel = None
            ow.connect = None

        try:
            await v.set_permissions(member, overwrite=ow)
            await interaction.response.send_message("✅ تم التحديث.", ephemeral=True)
        except discord.Forbidden:
            await interaction.response.send_message("❌ ما عندي صلاحية.", ephemeral=True)

class KickFromVoiceModal(discord.ui.Modal, title="طرد عضو من الروم"):
    user_id = discord.ui.TextInput(label="ID العضو")
    def __init__(self, voice_id: int):
        super().__init__()
        self.voice_id = voice_id
    async def on_submit(self, interaction: discord.Interaction):
        v = interaction.guild.get_channel(self.voice_id)
        if not isinstance(v, discord.VoiceChannel):
            return await interaction.response.send_message("الروم غير موجود.", ephemeral=True)
        try:
            uid = int(self.user_id.value.strip())
        except ValueError:
            return await interaction.response.send_message("ID غير صحيح.", ephemeral=True)
        member = interaction.guild.get_member(uid)
        if not member or not member.voice or not member.voice.channel or member.voice.channel.id != v.id:
            return await interaction.response.send_message("العضو غير موجود داخل الروم.", ephemeral=True)
        try:
            await member.move_to(None)
            await interaction.response.send_message("✅ تم طرده من الروم.", ephemeral=True)
        except discord.Forbidden:
            await interaction.response.send_message("❌ ما عندي صلاحية.", ephemeral=True)

class TransferOwnerModal(discord.ui.Modal, title="نقل ملكية الروم"):
    user_id = discord.ui.TextInput(label="ID العضو الجديد")
    def __init__(self, voice_id: int):
        super().__init__()
        self.voice_id = voice_id
    async def on_submit(self, interaction: discord.Interaction):
        try:
            uid = int(self.user_id.value.strip())
        except ValueError:
            return await interaction.response.send_message("ID غير صحيح.", ephemeral=True)
        member = interaction.guild.get_member(uid)
        if not member:
            return await interaction.response.send_message("العضو غير موجود.", ephemeral=True)
       

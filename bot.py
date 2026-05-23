        context.user_data["waiting_for_slip"] = True

async def handle_slip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.user_data.get("waiting_for_slip"):
        await update.message.reply_text("❗ /start နှိပ်ပြီး အဆင့်အတိုင်းလုပ်ပါ။")
        return

    photo = [-1]
    user = update.effective_user
    selected_dia = context.user_data.get("selected_dia", "မသိရသေး")

    # Admin ထံ ပြေစာပုံပို့ပါ
    await context.async def handle_slip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.user_data.get("waiting_for_slip"):
        await update.message.reply_text("❗ /start နှိပ်ပြီး အဆင့်အတိုင်းလုပ်ပါ။")
        return

    photo = update.message.photo[-1]
    user = update.effective_user
    selected_dia = context.user_data.get("selected_dia", "မသိရသေး")

    # Admin ထံ ပြေစာပုံပို့ပါ
    await context.bot.send_photo(
        chat_id=ADMIN_ID,
        photo=photo.file_id,
        caption=f"📥 ပြေစာအသစ်\n\n👤 အမည်: {user.first_name}\n🆔 ID: {user.id}\n💎 Diamond: {selected_dia}"
    )

    await update.message.reply_text("✅ ကျေးဇူးတင်ပါတယ်။ သင့်ပြေစာကို စစ်ဆေးနေပါတယ်။\n⏳ ခနစောင့်ပါ...")
    context.user_data["waiting_for_slip"] = False

async def approve(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("ခွင့်ပြုချက်မရှိပါ။")
        return
    if context.args:
        user_id = int(context.args[0])
        await context.bot.send_message(
            chat_id=user_id,
            text="✅ သင့်ငွေလွှဲကို အတည်ပြုပြီးပါပြီ။ Diamond မကြာမီရောက်ရှိပါမည်။"
        )
        await update.message.reply_text(f"User {user_id} ကို approve လုပ်ပြီးပါပြီ။")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.PHOTO, handle_slip))
    app.add_handler(CommandHandler("approve", approve))
    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()

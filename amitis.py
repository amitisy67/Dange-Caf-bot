from telegram.ext import ApplicationBuilder , ContextTypes,CommandHandler, MessageHandler , filters
from telegram import Update
from telegram import ReplyKeyboardMarkup

async def start(update:Update, context:ContextTypes.DEFAULT_TYPE):
    bottom =[
            ['☕ View menu'],['📞 Contact us'],['📍 Location'],['⭐ Customer feedback']
        ]
    make=ReplyKeyboardMarkup(
            bottom,
            resize_keyboard=True)
    await update.message.reply_text(
        
     '''''
Welcome to ☕ Welcome to Dange Café!

Your favorite café, just one message away! 🤎

We're here to make your café experience easier, faster, and sweeter!
Dange Café — A little coffee, a lot of happiness.✨ 
You can  select what you want from the bottoms below🤎
     '''''

    ,
    reply_markup=make 
    )
async def contact(update:Update, context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        '''
📱  restaurant phone number:09123456789
📧 email :cafe@gmail.com

'''
    )         
async def menu(update:Update, context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
     '''
☕ Coffee
- Espresso — $2.50
- Americano — $3.00
- Cappuccino — $3.80
- Caffè Latte — $4.00
- Caramel Macchiato — $4.50
- Mocha — $4.50
-------------------------
🧊 Cold Drinks
- Iced Americano — $3.50
- Iced Latte — $4.00
- Iced Mocha — $4.50
- Caramel Frappé — $4.80
- Vanilla Milkshake — $4.50
--------------------------
Desserts
- Classic Cheesecake — $4.50
- Chocolate Brownie — $3.50
- Tiramisu — $5.00
- Strawberry Cake — $4.80
- Chocolate Muffin — $3.00
‐------------------------------------------
🥪 Food & Snacks
- Chicken Sandwich — $6.50
- Grilled Cheese — $5.00
- Chicken Panini — $7.00
- Butter Croissant — $3.00
- French Toast — $5.50
-----------------------------------------
🍵 Other Beverages
- Green Tea — $2.50
- Earl Grey Tea — $2.80
- Matcha Latte — $4.50
- Hot Chocolate — $3.80
- Chamomile Tea — $2.50
     '''
     )
async def Location(update:Update, context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        '''
📍 Dange Café Location

123 Coffee Street, Downtown, New York, NY, USA.

Conveniently located in the heart of the city, near Central Park. ☕🤎

        '''
    )      
FEEDBACK =0

async def feedback_start(update, context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('what do you think of our service')
    await update.message.reply_text('rate us 1 to 5 ')
    return FEEDBACK
async def feedback_receive(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Thanks for your review! 🤎')
    

app = ApplicationBuilder().token('9073083123:AAF9wtH4yUhkrY4oM2XyShfZAn4Hb_Z7aS0').build() 
hi=CommandHandler('start',start)
app.add_handler(hi)
app.add_handler(MessageHandler(filters.Regex('^📞 Contact us$'), contact))
app.add_handler(MessageHandler(filters.Regex('^☕ View menu$'), menu))
app.add_handler(MessageHandler(filters.Regex('^📍 Location$'), Location))
app.add_handler(MessageHandler(filters.Regex('^⭐ Customer feedback$'), feedback_start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, feedback_receive))
app.run_polling()
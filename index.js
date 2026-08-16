import TelegramBot from 'node-telegram-bot-api';
import http from 'http';

const token = process.env.BOT_TOKEN;

if (!token) {
  console.error('8053676675:AAG-BA2tHYYvC2FD9WRT1wXUpsLT5QrPqII');
  process.exit(1);
}

const bot = new TelegramBot(token, { polling: true });

// 1. Команда /start с кнопками
bot.onText(/\/start/, (msg) => {
  const chatId = msg.chat.id;
  const name = msg.from.first_name || 'друг';

  const options = {
    reply_markup: {
      inline_keyboard: [
        [
          { text: '📂 Портфолио', callback_data: 'portfolio' },
          { text: '📞 Контакты', callback_data: 'contacts' }
        ]
      ]
    }
  };

  bot.sendMessage(
    chatId,
    `👋 Привет, ${name}!\n\nЯ бот-визитка progarma_bot.\n\nВыберите нужную опцию ниже:`,
    options
  );
});

// 2. Обработка нажатий на кнопки
bot.on('callback_query', (query) => {
  const chatId = query.message.chat.id;
  const data = query.data;

  // Обязательно подтверждаем клик
  bot.answerCallbackQuery(query.id);

  if (data === 'portfolio') {
    bot.sendMessage(
      chatId,
      '📂 Мои работы:\n\n• Web (HTML/CSS/JS)\n• 3D Моделирование (Blender)\n• Видеомонтаж'
    );
  } else if (data === 'contacts') {
    bot.sendMessage(
      chatId,
      '📞 Связь со мной:\n\nTelegram: @your_username'
    );
  }
});

// Сервер для Render
const server = http.createServer((req, res) => {
  res.writeHead(200, { 'Content-Type': 'text/plain' });
  res.end('Bot running');
});

const PORT = process.env.PORT || 10000;
server.listen(PORT, () => {
  console.log(`Server started on port ${PORT}`);
});
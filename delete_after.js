
/* Command: /delete_after */

var chatId = options.chat_id;
var messageId = options.message_id;

if (!chatId || !messageId) {
  return;
}

Api.deleteMessage({
  chat_id: chatId,
  message_id: messageId
});

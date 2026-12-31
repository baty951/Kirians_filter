from bot.database.crud import add_warning, count_warnings, reset_warnings
from support import DatabaseCase


class WarningScopeTests(DatabaseCase):
    async def test_reset_affects_only_selected_chat_and_user(self):
        chat_a, chat_b = -100111, -100222
        user_a, user_b = 101, 202
        async with self.sessions() as session:
            self.assertEqual(await add_warning(session, chat_a, user_a, None, "A1"), 1)
            self.assertEqual(await add_warning(session, chat_a, user_a, None, "A2"), 2)
            self.assertEqual(await add_warning(session, chat_a, user_b, None, "B1"), 1)
            self.assertEqual(await add_warning(session, chat_b, user_a, None, "C1"), 1)

            await reset_warnings(session, chat_a, user_a)

            self.assertEqual(await count_warnings(session, chat_a, user_a), 0)
            self.assertEqual(await count_warnings(session, chat_a, user_b), 1)
            self.assertEqual(await count_warnings(session, chat_b, user_a), 1)

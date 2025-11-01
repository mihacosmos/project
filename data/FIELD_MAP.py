# -*- coding: utf-8 -*-
"""
FIELD_MAP.py
Огромный словарь для форматтера: ключи → (эмодзи, читаемое название).
Собран из всех твоих пачек слов, можно расширять дальше.
"""

FIELD_MAP = {
    # если хочешь, можно положить сюда базовые ключи
}

# 👤 Персональные данные
FIELD_MAP.update({
    "fio": ("📛", "ФИО"),
    "firstname": ("📛", "Имя"),
    "lastname": ("📛", "Фамилия"),
    "middlename": ("📛", "Отчество"),
    "full_name": ("📛", "Полное имя"),
    "birth_date": ("📅", "Дата рождения"),
    "birthday": ("📅", "Дата рождения"),
    "birth_year": ("📅", "Год рождения"),
    "age": ("🎂", "Возраст"),
    "gender": ("⚧", "Пол"),
    "citizenship": ("🌐", "Гражданство"),
    "nationality": ("🌐", "Национальность"),
    "iin": ("🆔", "ИИН"),
    "snils": ("🆔", "СНИЛС"),
    "inn": ("💳", "ИНН"),

})

    # 📄 Документы
FIELD_MAP.update({
    "series": ("🛂", "Серия паспорта"),
    "number": ("🛂", "Номер паспорта"),
    "doc_num": ("🛂", "Документ"),
    "doc_type": ("📄", "Тип документа"),
    "issued_by": ("🏢", "Кем выдан"),
    "issue_date": ("📅", "Дата выдачи"),
    "pts": ("🚘", "ПТС"),
    "pts_date": ("📅", "Дата ПТС"),
    "vin": ("🚗", "VIN"),
    "ogrn": ("🏢", "ОГРН"),
    "kpp": ("🏢", "КПП"),

})

    # 📞 Контакты
FIELD_MAP.update({
    "phone": ("📞", "Телефон"),
    "tel": ("📞", "Телефон"),
    "mobile": ("📱", "Мобильный"),
    "email": ("📧", "Email"),
    "contact_person": ("👤", "Контактное лицо"),
    "contact_phone": ("📞", "Телефон контакта"),
    "contact_email": ("📧", "Email контакта"),

})

    # 🏠 Адреса
FIELD_MAP.update({
    "address": ("🏠", "Адрес"),
    "address_line1": ("🏠", "Адрес (строка 1)"),
    "address_line2": ("🏠", "Адрес (строка 2)"),
    "address_city": ("🏙️", "Город"),
    "address_region": ("🌍", "Регион"),
    "address_street": ("🚏", "Улица"),
    "address_home": ("🏠", "Дом"),
    "address_flat": ("🏢", "Квартира"),
    "address_postcode": ("📮", "Почтовый индекс"),
    "location": ("📍", "Локация"),

})

    # 💳 Финансы
FIELD_MAP.update({
    "account": ("🏦", "Счёт"),
    "account_number": ("🏦", "Номер счёта"),
    "account_name": ("🏦", "Название счёта"),
    "balance": ("💰", "Баланс"),
    "amount": ("💵", "Сумма"),
    "currency": ("💱", "Валюта"),
    "order_number": ("🧾", "Номер заказа"),
    "orderstatus": ("📦", "Статус заказа"),
    "pan": ("💳", "Номер карты"),
    "card_number": ("💳", "Карта"),
    "card_type": ("💳", "Тип карты"),
    "approvalCode": ("✅", "Код авторизации"),

})

    # 🚘 Транспорт
FIELD_MAP.update({
    "car": ("🚗", "Автомобиль"),
    "car_brand": ("🚘", "Марка авто"),
    "car_number": ("🚘", "Номер авто"),
    "car_body_number": ("🚘", "Кузов"),
    "hp_power": ("⚡", "Мощность (л.с.)"),
    "svehicle": ("🚙", "Транспортное средство"),

})

    # 📅 Даты
FIELD_MAP.update({
    "registrationdate": ("🗓️", "Дата регистрации"),
    "create_date": ("🗓️", "Дата создания"),
    "created_at": ("🗓️", "Создано"),
    "lastopendate": ("🗓️", "Последнее открытие"),
    "lastsessionday": ("🗓️", "Последняя сессия"),
    "arrival_date": ("🛬", "Дата прибытия"),
    "departure_date": ("🛫", "Дата выезда"),
    "cancel_date": ("❌", "Дата отмены"),

})

    # 👨‍💻 Аккаунты
FIELD_MAP.update({
    "login": ("🔑", "Логин"),
    "username": ("👤", "Имя пользователя"),
    "password": ("🔒", "Пароль"),
    "active": ("✅", "Активен"),
    "status": ("📊", "Статус"),
    "platformfamilyreg": ("💻", "Регистрация платформы"),

})

    # 🏢 Организации
FIELD_MAP.update({
    "company": ("🏢", "Компания"),
    "company_name": ("🏢", "Название компании"),
    "company_inn": ("🏢", "ИНН компании"),
    "company_id": ("🏢", "ID компании"),
    "branch": ("🏢", "Филиал"),
    "department": ("🏢", "Отдел"),

})

    # 📚 Прочее
FIELD_MAP.update({
    "errorcode": ("⚠️", "Код ошибки"),
    "errormessage": ("⚠️", "Сообщение об ошибке"),
    "comment": ("💬", "Комментарий"),
    "notes": ("📝", "Заметки"),
    "avatar_url": ("🖼️", "Аватар"),
    "bio": ("📖", "Биография"),

})

    # … и далее все остальные блоки, которые мы с тобой собрали:
FIELD_MAP.update({
})

    # паспорта, пароли, платежи, соцсети, работа, регионы, визы, VK, Twitter, YouTube, документы на русском и т.д.
FIELD_MAP.update({
})

    # (всё уже включено в этот единый словарь)
FIELD_MAP.update({
})

    # 👤 Персональные данные
FIELD_MAP.update({

})

    # 📄 Документы
FIELD_MAP.update({

})

    # 📞 Контакты
FIELD_MAP.update({

})

    # 🏠 Адреса
FIELD_MAP.update({

})

    # 💳 Финансы
FIELD_MAP.update({

})

    # 🚘 Транспорт
FIELD_MAP.update({

})

    # 📅 Даты
FIELD_MAP.update({

})

    # 👨‍💻 Аккаунты
FIELD_MAP.update({

})

    # 🏢 Организации
FIELD_MAP.update({
})

    # 👤 Персональные данные
FIELD_MAP.update({

})

    # 📄 Документы
FIELD_MAP.update({

})

    # 📞 Контакты
FIELD_MAP.update({

})

    # 🏠 Адреса
FIELD_MAP.update({

})

    # 💳 Финансы
FIELD_MAP.update({

})

    # 🚘 Транспорт
FIELD_MAP.update({

})

    # 📅 Даты
FIELD_MAP.update({

})

    # 👨‍💻 Аккаунты
FIELD_MAP.update({

})

    # 🏢 Организации
FIELD_MAP.update({

})

    # 📚 Прочее
FIELD_MAP.update({
})

    # 🏞️ Интересы
FIELD_MAP.update({
    "outdoor_sports_lover": ("⛷️", "Любитель активного отдыха"),

})

    # ⚖️ Организации / госструктуры
FIELD_MAP.update({
    "ovd": ("🏢", "ОВД"),

})

    # 📊 Статусы
FIELD_MAP.update({
    "overdue": ("⏰", "Просрочено"),
    "owner": ("👤", "Владелец"),
    "package": ("📦", "Пакет"),
    "page_title": ("📄", "Заголовок страницы"),

})

    # 💰 Оплаты
FIELD_MAP.update({
    "paid": ("💵", "Оплачено"),
    "paid_rub": ("💵", "Оплачено (RUB)"),
    "paid_total": ("💵", "Итого оплачено"),
    "parameters": ("⚙️", "Параметры"),

})

    # 👨‍👩‍👧 Родители
FIELD_MAP.update({
    "parent": ("👨‍👩‍👧", "Родитель"),
    "parent_email": ("📧", "Email родителя"),
    "parent_fullname": ("📛", "ФИО родителя"),
    "parent_gemotest_id": ("🧬", "ID родителя (Гемотест)"),
    "parent_phone": ("📞", "Телефон родителя"),
    "parents": ("👨‍👩‍👧", "Родители"),

})

    # 🤝 Партнёры
FIELD_MAP.update({
    "partner": ("🤝", "Партнёр"),
    "partner_data": ("📊", "Данные партнёра"),
    "partner_first_visited_at": ("🗓️", "Первый визит партнёра"),
    "partner_key": ("🔑", "Ключ партнёра"),

})

    # 🛂 Паспорт
FIELD_MAP.update({
    "pasport_number": ("🛂", "Номер паспорта"),
    "pasport_serie": ("🛂", "Серия паспорта"),
    "passport_address": ("🏠", "Адрес по паспорту"),
    "passport_code": ("🔢", "Код подразделения"),
    "passport_country": ("🌍", "Страна паспорта"),
    "passport_date": ("📅", "Дата паспорта"),
    "passport_expire_date": ("📅", "Срок действия паспорта"),
    "passport_expires_on": ("📅", "Срок действия паспорта"),
    "passport_expiry_date": ("📅", "Срок действия паспорта"),
    "passport_given": ("🏢", "Кем выдан паспорт"),
    "passport_info": ("📄", "Инфо паспорта"),
    "passport_issue": ("📅", "Дата выдачи паспорта"),
    "passport_issue_date": ("📅", "Дата выдачи паспорта"),
    "passport_issued_date": ("📅", "Дата выдачи паспорта"),
    "passport_issued_on": ("📅", "Дата выдачи паспорта"),
    "passport_issued_region": ("🌍", "Регион выдачи паспорта"),
    "passport_issuer": ("🏢", "Орган выдачи паспорта"),
    "passport_prefix": ("🔹", "Префикс паспорта"),
    "passport_registration_date": ("🗓️", "Дата регистрации паспорта"),

})

    # 🔒 Пароли
FIELD_MAP.update({
    "password1": ("🔒", "Пароль 1"),
    "password2": ("🔒", "Пароль 2"),
    "password3": ("🔒", "Пароль 3"),
    "password_algorithm": ("⚙️", "Алгоритм пароля"),
    "password_confirm": ("🔒", "Подтверждение пароля"),
    "password_date": ("📅", "Дата пароля"),
    "password_hash": ("🔑", "Хэш пароля"),
    "password_md5": ("🔑", "Пароль (MD5)"),
    "password_salt": ("🧂", "Соль пароля"),
    "password_sha1": ("🔑", "Пароль (SHA1)"),
    "password_version": ("🔹", "Версия пароля"),
    "passwords": ("🔒", "Пароли"),

})

    # 💳 Платежи
FIELD_MAP.update({
    "pay_method": ("💳", "Метод оплаты"),
    "payeer": ("💳", "Payeer"),
    "payerCurrency": ("💱", "Валюта плательщика"),
    "payerSum": ("💵", "Сумма плательщика"),
    "payer_address": ("🏠", "Адрес плательщика"),
    "payment": ("💳", "Платёж"),
    "paymentType": ("💳", "Тип платежа"),
    "payment_address": ("🏠", "Адрес оплаты"),
    "payment_address_1": ("🏠", "Адрес оплаты 1"),
    "payment_address_2": ("🏠", "Адрес оплаты 2"),
    "payment_address_format": ("📄", "Формат адреса оплаты"),
    "payment_amount": ("💵", "Сумма платежа"),
    "payment_city": ("🏙️", "Город оплаты"),
    "payment_company": ("🏢", "Компания оплаты"),
    "payment_country": ("🌍", "Страна оплаты"),
    "payment_country_id": ("🌍", "ID страны оплаты"),
    "payment_firstname": ("📛", "Имя плательщика"),
    "payment_lastname": ("📛", "Фамилия плательщика"),
    "payment_method": ("💳", "Метод оплаты"),
    "payment_option": ("💳", "Опция оплаты"),
    "payment_postcode": ("📮", "Индекс оплаты"),
    "payment_status": ("📊", "Статус платежа"),
    "payment_type": ("💳", "Тип платежа"),
    "payment_zone": ("🌍", "Зона оплаты"),
    "payments": ("💳", "Платежи"),
    "paypal": ("💳", "PayPal"),
    "paypal_email": ("📧", "PayPal Email"),

})

    # 👨‍👩‍👧 Персональные
FIELD_MAP.update({
    "permanent_address": ("🏠", "Постоянный адрес"),
    "person": ("👤", "Персона"),
    "person_details": ("📄", "Детали персоны"),
    "person_type_id": ("🔹", "Тип персоны"),
    "personal": ("👤", "Персональные данные"),
    "personal_birthdate": ("📅", "Дата рождения"),
    "personal_birthday": ("📅", "День рождения"),
    "personal_city": ("🏙️", "Город"),
    "personal_country": ("🌍", "Страна"),
    "personal_gender": ("⚧", "Пол"),
    "personal_phone": ("📞", "Телефон"),
    "personal_mobile": ("📱", "Мобильный"),
    "personal_email": ("📧", "Email"),
    "personal_photo": ("🖼️", "Фото"),
    "personal_profession": ("💼", "Профессия"),
    "personal_site": ("🌐", "Сайт"),
    "personal_state": ("🌍", "Регион"),
    "personal_street": ("🚏", "Улица"),
    "personal_zip": ("📮", "Индекс"),

})

    # 📞 Телефоны
FIELD_MAP.update({
    "phone1": ("📞", "Телефон 1"),
    "phone2": ("📞", "Телефон 2"),
    "phone3": ("📞", "Телефон 3"),
    "phone_2": ("📞", "Телефон 2"),
    "phone_contact": ("📞", "Телефон (контакт)"),
    "phone_work": ("📞", "Рабочий телефон"),
    "phone_operator": ("📡", "Оператор"),
    "phones": ("📞", "Телефоны"),

})

    # 🖼️ Фото
FIELD_MAP.update({
    "photo": ("🖼️", "Фото"),
    "photo_50": ("🖼️", "Фото 50px"),
    "photo_100": ("🖼️", "Фото 100px"),
    "photo_200": ("🖼️", "Фото 200px"),
    "photo_200_orig": ("🖼️", "Фото 200px (ориг.)"),
    "photo_400_orig": ("🖼️", "Фото 400px (ориг.)"),
    "photo_max": ("🖼️", "Фото (макс)"),
    "photo_max_orig": ("🖼️", "Фото (макс, оригинал)"),
})

    # 🖼️ Фото (продолжение)
FIELD_MAP.update({
    "photo_id": ("🖼️", "ID фото"),
    "photo_url": ("🖼️", "URL фото"),
    "photography": ("📸", "Фотография"),
    "pictures": ("🖼️", "Картинки"),

})

    # ✈️ Путешествия / транспорт
FIELD_MAP.update({
    "pickup_point": ("📍", "Пункт выдачи"),
    "passenger_document_number_and_name": ("🛂", "Документ пассажира"),
    "passenger_info": ("👤", "Инфо пассажира"),

})

    # 🔒 Хэши / пароли (дополнительно)
FIELD_MAP.update({
    "pass_hash": ("🔑", "Хэш пароля"),

})

    # 👨‍👩‍👧 Родственные данные (дополнительно)
FIELD_MAP.update({
    "patronymic_1": ("📛", "Отчество (вариант 1)"),
    "patronymic_lat": ("📛", "Отчество (латиница)"),

})

    # 💳 Платежи (дополнительно)
FIELD_MAP.update({
    "pen_records_count": ("📊", "Количество штрафных записей"),
    "penalty_days": ("⏰", "Дни просрочки"),
    "penalty_per_day": ("💵", "Штраф в день"),
    "pension_case_number": ("📑", "Номер пенсионного дела"),
    "pension_flag": ("🏦", "Пенсионный статус"),
    "pensionnoe": ("🏦", "Пенсионное"),

})

    # 👥 Люди
FIELD_MAP.update({
    "people": ("👥", "Люди"),
    "personalsite": ("🌐", "Персональный сайт"),
    "persons": ("👥", "Персоны"),
    "personsUpdatedAt": ("🗓️", "Дата обновления персон"),

})

    # 🐾 Домашние животные
FIELD_MAP.update({
    "pets": ("🐾", "Домашние животные"),

})

    # 📞 Телефоны (дополнительно)
FIELD_MAP.update({
    "phone_change_time": ("⏰", "Время смены телефона"),
    "phone_confirmed_at": ("✅", "Телефон подтверждён"),
    "phone_data": ("📊", "Данные телефона"),
    "phone_date": ("📅", "Дата телефона"),
    "phone_old": ("📞", "Старый телефон"),
    "phones_info": ("📊", "Инфо телефонов"),

})

    # 🖼️ Фото (дополнительно)
FIELD_MAP.update({
    "avatar": ("🖼️", "Аватар"),
    "avatarThumb": ("🖼️", "Аватар (мини)"),
    "avatarMedium": ("🖼️", "Аватар (средний)"),
    "avatarLarger": ("🖼️", "Аватар (большой)"),
    "avatar_date": ("📅", "Дата аватара"),

})

    # 🎨 Прочее
FIELD_MAP.update({
    "piercing": ("✨", "Пирсинг"),
})

    # 📅 Даты
FIELD_MAP.update({
    "pkb_upload_date": ("📅", "Дата загрузки PKB"),
    "policy_date": ("📅", "Дата полиса"),
    "polis_date": ("📅", "Дата полиса"),
    "polis_end_date": ("📅", "Дата окончания полиса"),
    "polis_given_date": ("📅", "Дата выдачи полиса"),
    "pub_date": ("📅", "Дата публикации"),
    "purchase_date": ("📅", "Дата покупки"),
    "purchase_doc_date": ("📅", "Дата документа покупки"),
    "purchase_sale_document_date": ("📅", "Дата продажи"),
    "purchase_time": ("⏰", "Время покупки"),
    "question_date": ("📅", "Дата вопроса"),
    "reg_date": ("📅", "Дата регистрации"),
    "reg_in_date": ("📅", "Дата внесения"),
    "reg_law_date": ("📅", "Дата закона"),
    "reg_off_date": ("📅", "Дата окончания регистрации"),
    "reg_time": ("⏰", "Время регистрации"),
    "register_date": ("📅", "Дата регистрации"),
    "registered_at": ("📅", "Дата регистрации"),
    "registration_date": ("📅", "Дата регистрации"),
    "registration_out_date": ("📅", "Дата окончания регистрации"),
    "review_date": ("📅", "Дата отзыва"),
    "returned_date": ("📅", "Дата возврата"),
    "sales_date": ("📅", "Дата продажи"),
    "school_end_year": ("📅", "Год окончания школы"),
    "signup_date": ("📅", "Дата регистрации"),

})

    # 📍 Места
FIELD_MAP.update({
    "place": ("📍", "Место"),
    "place_of_birth": ("🍼", "Место рождения"),
    "place_of_work": ("💼", "Место работы"),
    "place_type": ("📍", "Тип места"),
    "places": ("📍", "Места"),
    "places_number": ("🔢", "Количество мест"),
    "province": ("🌍", "Провинция"),
    "region": ("🌍", "Регион"),
    "region_name": ("🌍", "Название региона"),
    "region_code": ("🔢", "Код региона"),
    "region_id": ("🆔", "ID региона"),
    "region_of_registration": ("🌍", "Регион регистрации"),
    "registration_address": ("🏠", "Адрес регистрации"),
    "residence": ("🏠", "Место жительства"),
    "residence_address": ("🏠", "Адрес проживания"),
    "real_address": ("🏠", "Фактический адрес"),

})

    # 💳 Финансы / платежи
FIELD_MAP.update({
    "pm_all": ("💰", "Все сообщения/суммы"),
    "pm_total": ("💰", "Всего PM"),
    "pm_unread": ("📩", "Непрочитанные PM"),
    "points": ("⭐", "Баллы"),
    "points_vote": ("🗳️", "Голоса"),
    "policy_number": ("📑", "Номер полиса"),
    "polis": ("📑", "Полис"),
    "polis_number": ("📑", "Номер полиса"),
    "polis_serie": ("📑", "Серия полиса"),
    "premium_credit_card_exist": ("💳", "Премиальная карта"),
    "price": ("💵", "Цена"),
    "price_delivery": ("🚚", "Стоимость доставки"),
    "price_new": ("💵", "Новая цена"),
    "price_old": ("💵", "Старая цена"),
    "price_products": ("💵", "Цена товаров"),
    "price_w_disc": ("💵", "Цена со скидкой"),
    "price_wo_disc": ("💵", "Цена без скидки"),
    "profit": ("💰", "Прибыль"),
    "purchase": ("🛒", "Покупка"),
    "purchase_doc": ("📑", "Документ покупки"),
    "purchase_location": ("📍", "Место покупки"),
    "purchase_price": ("💵", "Цена покупки"),
    "purchase_price_with_discount": ("💵", "Цена покупки со скидкой"),
    "purse": ("👛", "Кошелёк"),
    "qiwi": ("💳", "Qiwi"),

})

    # 🛂 Документы
FIELD_MAP.update({
    "prev_PTS": ("🚘", "Предыдущий ПТС"),
    "pts_owners_count": ("👥", "Количество владельцев ПТС"),
    "post_passport_bc": ("🛂", "Паспорт (почта)"),
    "reg_document": ("📑", "Регистрационный документ"),
    "register_doc_number": ("📑", "Номер регистрационного документа"),
    "register_doc_serie": ("📑", "Серия регистрационного документа"),

})

    # 📨 Почта
FIELD_MAP.update({
    "post": ("📮", "Почта"),
    "post_count": ("📮", "Количество постов"),
    "post_index": ("📮", "Почтовый индекс"),
    "post_office": ("🏤", "Почтовое отделение"),
    "postalCode": ("📮", "Почтовый индекс"),
    "postal_code": ("📮", "Почтовый индекс"),
    "postal_index": ("📮", "Почтовый индекс"),
    "postcode": ("📮", "Почтовый индекс"),
    "postnum": ("📮", "Номер почтового отделения"),

})

    # 🌐 Соцсети / профили
FIELD_MAP.update({
    "poker_nickname": ("🎲", "Псевдоним (покер)"),
    "posts": ("📝", "Посты"),
    "posts_count": ("📝", "Количество постов"),
    "profile_banner_url": ("🖼️", "Баннер профиля"),
    "profile_image_url_https": ("🖼️", "Фото профиля"),
    "profile_link": ("🔗", "Ссылка профиля"),
    "profile_pic": ("🖼️", "Фото профиля"),
    "profile_url": ("🔗", "URL профиля"),
    "profile_visits": ("👀", "Посещения профиля"),
    "profiles": ("👥", "Профили"),
    "public_email": ("📧", "Публичный email"),
    "public_organization": ("🏢", "Публичная организация"),
    "public_phone": ("📞", "Публичный телефон"),

})

    # 👔 Работа / должности
FIELD_MAP.update({
    "political_contributor": ("🏛️", "Политический вкладчик"),
    "position": ("💼", "Должность"),
    "pref_salary": ("💵", "Желаемая зарплата"),
    "pref_schedule": ("📅", "Желаемый график"),
    "profession": ("💼", "Профессия"),

})

    # 📊 Прочее
FIELD_MAP.update({
    "prefix": ("🔹", "Префикс"),
    "priority_ticket": ("🎟️", "Приоритетный билет"),
    "pro": ("⭐", "Pro статус"),
    "pro_account": ("⭐", "Pro аккаунт"),
    "product": ("📦", "Товар"),
    "product3": ("📦", "Товар 3"),
    "product_name": ("📦", "Название товара"),
    "product_price": ("💵", "Цена товара"),
    "product_status": ("📊", "Статус товара"),
    "products": ("📦", "Товары"),
    "project": ("📂", "Проект"),
    "projectId": ("🆔", "ID проекта"),
    "property_end_date": ("📅", "Дата окончания собственности"),
    "protected": ("🔒", "Защищено"),
})

    # 🌍 География / регионы
FIELD_MAP.update({
    "raion": ("🌍", "Район"),
    "region_unsubscribe": ("🌍", "Регион (отписка)"),
    "regions": ("🌍", "Регионы"),
    "register_region": ("🌍", "Регион регистрации"),
    "register_provinces": ("🌍", "Провинции регистрации"),
    "rural_council": ("🏘️", "Сельсовет"),

})

    # 📅 Даты / регистрация
FIELD_MAP.update({
    "reg": ("🗓️", "Регистрация"),
    "reg_address": ("🏠", "Адрес регистрации"),
    "reg_center_id": ("🆔", "ID центра регистрации"),
    "reg_ip": ("💻", "IP при регистрации"),
    "reg_law_number": ("📑", "Номер закона"),
    "reg_number": ("📑", "Регистрационный номер"),
    "reg_ovd": ("🏢", "ОВД регистрации"),
    "regdate": ("🗓️", "Дата регистрации"),
    "register": ("🗓️", "Регистрация"),
    "registerDate": ("🗓️", "Дата регистрации"),
    "register_code": ("🔢", "Код регистрации"),
    "register_ip": ("💻", "IP регистрации"),
    "registered": ("🗓️", "Зарегистрирован"),
    "registered_complaints": ("⚠️", "Жалобы зарегистрированы"),
    "registered_in_the_subdivision": ("🏢", "Зарегистрирован в подразделении"),
    "registration_area": ("🌍", "Регион регистрации"),
    "registration_authority": ("🏢", "Орган регистрации"),
    "registration_fullname": ("📛", "ФИО при регистрации"),
    "registration_location": ("📍", "Место регистрации"),
    "registration_number": ("🔢", "Номер регистрации"),
    "registration_sign": ("✍️", "Подпись при регистрации"),
    "registration_status": ("📊", "Статус регистрации"),
    "registration_subdivision": ("🏢", "Подразделение регистрации"),
    "registration_type": ("📑", "Тип регистрации"),
    "registry": ("📑", "Реестр"),
    "registry_office": ("🏢", "ЗАГС"),

})

    # 📖 Религия / отношения
FIELD_MAP.update({
    "relation": ("🤝", "Отношение"),
    "relation_partner": ("💞", "Партнёр"),
    "relationship": ("💞", "Отношения"),
    "relatives": ("👨‍👩‍👧", "Родственники"),
    "relevance": ("📊", "Актуальность"),
    "religion_code": ("⛪", "Код религии"),
    "religious_contributor": ("⛪", "Религиозный вкладчик"),
    "religious_magazine": ("📖", "Религиозный журнал"),

})

    # 📦 Получение / доставка
FIELD_MAP.update({
    "received_onetime_passes": ("🎟️", "Разовые пропуска"),
    "received_work_passes": ("🎟️", "Рабочие пропуска"),
    "receiver": ("📥", "Получатель"),
    "receiver_name": ("📛", "Имя получателя"),
    "receiving_address": ("🏠", "Адрес получения"),
    "receiving_home": ("🏠", "Дом получения"),
    "receiving_method": ("📦", "Метод получения"),
    "receiving_party": ("👥", "Сторона получения"),
    "receiving_street": ("🚏", "Улица получения"),
    "recepient_name": ("📛", "Имя получателя"),
    "recipient_surname": ("📛", "Фамилия получателя"),

})

    # 📊 Рекомендации / рефералы
FIELD_MAP.update({
    "recommend_level": ("⭐", "Уровень рекомендации"),
    "recommendations": ("⭐", "Рекомендации"),
    "recovery": ("🔄", "Восстановление"),
    "referal": ("🔗", "Реферал"),
    "referer_id": ("🆔", "ID реферера"),
    "referrals": ("🔗", "Рефералы"),
    "referrals_count": ("🔢", "Количество рефералов"),
    "referrer_by": ("🔗", "Приглашён"),
    "referurl": ("🔗", "URL реферала"),

})

    # 💰 Финансы
FIELD_MAP.update({
    "refinance_lender_name": ("🏦", "Кредитор рефинансирования"),
    "requested_loan_amount": ("💵", "Запрошенная сумма кредита"),
    "revenue": ("💰", "Доход"),
    "revenues": ("💰", "Доходы"),
    "spent_money": ("💸", "Потраченные деньги"),

})

    # 📑 Прочее
FIELD_MAP.update({
    "reason": ("ℹ️", "Причина"),
    "reason_failed": ("❌", "Причина отказа"),
    "remarks": ("💬", "Примечания"),
    "remote_control_number": ("🎛️", "Номер пульта"),
    "remote_work": ("💻", "Удалённая работа"),
    "removal_reason": ("❌", "Причина удаления"),
    "repeat": ("🔁", "Повтор"),
    "representation": ("👤", "Представительство"),
    "representative": ("👤", "Представитель"),
    "represents": ("👥", "Представляет"),
    "reputation": ("⭐", "Репутация"),
    "reput_plus": ("➕", "Положительная репутация"),
    "reput_minus": ("➖", "Отрицательная репутация"),
    "request": ("📩", "Запрос"),
    "request_by": ("👤", "Запрос от"),
    "request_source": ("🌐", "Источник запроса"),
    "request_status": ("📊", "Статус запроса"),
    "require_phone_verify": ("📞", "Требуется верификация телефона"),
    "required": ("❗", "Обязательное поле"),
    "reset_password_sent_at": ("📅", "Дата отправки сброса пароля"),
    "resolution": ("📑", "Резолюция"),
    "restricted": ("🚫", "Ограничено"),
    "restricted_days": ("📅", "Ограниченные дни"),
    "result": ("📊", "Результат"),
    "role": ("🎭", "Роль"),
    "role_in_contest": ("🏆", "Роль в конкурсе"),
    "role_in_event": ("🎉", "Роль в событии"),
    "roles": ("🎭", "Роли"),
    "room": ("🚪", "Комната"),
    "rooms": ("🚪", "Комнаты"),
    "route": ("🛣️", "Маршрут"),
})

    # 📰 СМИ / источники
FIELD_MAP.update({
    "rbk": ("📰", "РБК"),
    "rcpn_name": ("🏢", "Название РЦПН"),

})

    # 🏠 Адреса / реальные данные
FIELD_MAP.update({
    "real_ip": ("💻", "Реальный IP"),
    "real_name": ("📛", "Настоящее имя"),
    "realname": ("📛", "Настоящее имя"),

})

    # ℹ️ Причины / статусы
FIELD_MAP.update({

})

    # 📩 Пропуска / доступ
FIELD_MAP.update({

})

    # 📥 Получатели
FIELD_MAP.update({

})

    # ⭐ Рекомендации / отзывы
FIELD_MAP.update({

})

    # 🔄 Восстановление / рефералы
FIELD_MAP.update({

})

    # 🏦 Финансы / кредиты
FIELD_MAP.update({

})

    # 📅 Регистрация (дополнительно)
FIELD_MAP.update({

})

    # 🌍 Регионы
FIELD_MAP.update({

})

    # 🗂️ Регистры
FIELD_MAP.update({

})

    # 🏠 Адреса регистрации
FIELD_MAP.update({

})

    # 📑 Реестры
FIELD_MAP.update({

})

    # ⚖️ Прочее
FIELD_MAP.update({
    "reject_reason": ("❌", "Причина отказа"),
    "relocity_invoice_attachments": ("📎", "Вложения счёта Relocity"),

})

    # 📝 Прочее
FIELD_MAP.update({
})

    # 🏠 Помещения
FIELD_MAP.update({

})

    # 🚨 Розыск
FIELD_MAP.update({
    "rozysk-initiator": ("🚨", "Инициатор розыска"),
    "rozysk_info": ("🚨", "Информация о розыске"),
    "rozysk_stopped": ("🛑", "Розыск прекращён"),

})

    # 📦 Штрихкоды / коды
FIELD_MAP.update({
    "rpobarcode_ccode": ("🔢", "Штрихкод RPO"),

})

    # 🏘️ Населённые пункты
FIELD_MAP.update({
    "s_records_count": ("📊", "Количество записей S"),

})

    # 📅 Импорт / даты
FIELD_MAP.update({
    "sa_import_dat": ("📅", "Дата импорта SA"),
    "saie": ("📑", "SAIE"),

})

    # 💵 Зарплата / доходы
FIELD_MAP.update({
    "salary": ("💵", "Зарплата"),
    "sale_price": ("💵", "Цена продажи"),

})

    # 🔒 Безопасность / идентификаторы
FIELD_MAP.update({
    "salt": ("🧂", "Соль"),
    "sber_id": ("🏦", "Сбер ID"),
    "sbis_id": ("🏦", "СБИС ID"),
    "scam": ("🚫", "Мошенничество"),

})

    # 📑 Схемы
FIELD_MAP.update({
    "scheme_id": ("🆔", "ID схемы"),
    "scheme_valid": ("✅", "Схема валидна"),

})

    # 🏫 Образование
FIELD_MAP.update({
    "school": ("🏫", "Школа"),
    "school_class": ("🏫", "Класс"),
    "school_code": ("🏫", "Код школы"),
    "school_number": ("🏫", "Номер школы"),
    "school_title": ("🏫", "Название школы"),
    "schoolclass_id": ("🆔", "ID класса"),
    "schools": ("🏫", "Школы"),

})

    # 📊 Оценки / баллы
FIELD_MAP.update({
    "score": ("📊", "Счёт / балл"),

})

    # 🌐 Соцсети / профили
FIELD_MAP.update({
    "screen_name": ("👤", "Никнейм"),
    "search_title": ("🔍", "Заголовок поиска"),

})

    # 🚍 Транспорт / места
FIELD_MAP.update({
    "seat": ("💺", "Место"),
    "seat_count": ("🔢", "Количество мест"),
    "seat_number": ("💺", "Номер места"),

})

    # 🔑 Идентификаторы
FIELD_MAP.update({
    "secUid": ("🆔", "SecUID"),
    "second_name": ("📛", "Второе имя"),
    "second_okved_code": ("🔢", "Код ОКВЭД (второй)"),
    "secondary_group_ids": ("🆔", "ID вторичных групп"),

})

    # 🔒 Секреты / вопросы
FIELD_MAP.update({
    "secret": ("🔒", "Секрет"),
    "secret_answer_hash": ("🔑", "Хэш ответа на секретный вопрос"),
    "secret_pass": ("🔒", "Секретный пароль"),
    "secret_question": ("❓", "Секретный вопрос"),
    "security_question": ("❓", "Секретный вопрос"),
    "security_question_answer": ("✍️", "Ответ на секретный вопрос"),

})

    # 🛒 Продажи
FIELD_MAP.update({
    "sell_point": ("🏪", "Точка продаж"),
    "seller": ("👤", "Продавец"),
    "seller_name": ("📛", "Имя продавца"),
    "seller_phone": ("📞", "Телефон продавца"),

})

    # 📡 Отправка
FIELD_MAP.update({
    "send_failures_changed": ("⚠️", "Изменения ошибок отправки"),
    "send_failures_count": ("⚠️", "Количество ошибок отправки"),

})

    # 📱 SIM / серийные номера
FIELD_MAP.update({
    "serial_sim": ("📱", "Серийный номер SIM"),
    "serie": ("🛂", "Серия"),
    "serie_number": ("🛂", "Номер серии"),

})

    # 🌐 Серверы / сервисы
FIELD_MAP.update({
    "server_id": ("🆔", "ID сервера"),
    "server_name": ("💻", "Имя сервера"),
    "service": ("🛠️", "Сервис"),
    "service_data": ("📊", "Данные сервиса"),
    "service_level_2": ("📊", "Уровень сервиса 2"),
    "service_level_3": ("📊", "Уровень сервиса 3"),
    "service_name": ("🛠️", "Название сервиса"),

})

    # 🖥️ Сессии / настройки
FIELD_MAP.update({
    "session": ("💻", "Сессия"),
    "settings": ("⚙️", "Настройки"),

})

    # 🏘️ Населённые пункты
FIELD_MAP.update({
    "settlement": ("🏘️", "Поселение"),
    "settlement_accept_name": ("📛", "Название поселения (принято)"),
    "settlement_account": ("🏦", "Счёт поселения"),
    "settlement_to_name": ("📛", "Название поселения (кому)"),

})

    # ⚧ Пол
FIELD_MAP.update({
    "sex": ("⚧", "Пол"),

})

    # 🔑 Хэши
FIELD_MAP.update({
    "sha1": ("🔑", "SHA1"),

})

    # 🧪 Анализы
FIELD_MAP.update({
    "share_analyzes": ("🧪", "Анализы"),

})

    # 🚢 Доставка / перевозки
FIELD_MAP.update({
    "ship": ("🚢", "Корабль"),
    "shiping_address_1": ("🏠", "Адрес доставки 1"),
    "shipping": ("🚚", "Доставка"),
    "shipping_address": ("🏠", "Адрес доставки"),
    "shipping_address_1": ("🏠", "Адрес доставки 1"),
    "shipping_address_2": ("🏠", "Адрес доставки 2"),
    "shipping_address_format": ("📄", "Формат адреса доставки"),
    "shipping_center": ("🏢", "Центр доставки"),
    "shipping_city": ("🏙️", "Город доставки"),
    "shipping_company": ("🏢", "Компания доставки"),
    "shipping_cost": ("💵", "Стоимость доставки"),
    "shipping_country": ("🌍", "Страна доставки"),
    "shipping_country_id": ("🆔", "ID страны доставки"),
    "shipping_description": ("📄", "Описание доставки"),
    "shipping_firstname": ("📛", "Имя получателя доставки"),
    "shipping_fullname": ("📛", "ФИО получателя доставки"),
    "shipping_lastname": ("📛", "Фамилия получателя доставки"),
    "shipping_method": ("🚚", "Метод доставки"),
    "shipping_name": ("📛", "Имя доставки"),
    "shipping_postcode": ("📮", "Индекс доставки"),
    "shipping_zone": ("🌍", "Зона доставки"),
    "shipping_zone_id": ("🆔", "ID зоны доставки"),
    "shippinh_payment_method": ("💳", "Метод оплаты доставки"),

})

    # 👟 Размеры
FIELD_MAP.update({
    "shoe_size": ("👟", "Размер обуви"),
    "shoes_size": ("👟", "Размер обуви"),

})

    # 🏪 Магазины
FIELD_MAP.update({
    "shop_address": ("🏪", "Адрес магазина"),

})

    # 🏥 Больничные
FIELD_MAP.update({
    "sick_leave": ("🤒", "Больничный"),

})

    # ✍️ Подписи
FIELD_MAP.update({
    "signature": ("✍️", "Подпись"),

})

    # 📅 Регистрация
FIELD_MAP.update({

})

    # 📡 SIP / сайты
FIELD_MAP.update({
    "sip_id": ("🆔", "SIP ID"),
    "site": ("🌐", "Сайт"),
    "site_header": ("📰", "Заголовок сайта"),
    "site_id": ("🆔", "ID сайта"),
    "site_name": ("🌐", "Название сайта"),

})

    # 📏 Размеры
FIELD_MAP.update({
    "size_group": ("📏", "Группа размеров"),

})

    # 🛠️ Навыки
FIELD_MAP.update({
    "skills": ("🛠️", "Навыки"),

})

    # 💳 Платежные системы
FIELD_MAP.update({
    "skrill": ("💳", "Skrill"),

})

    # 📞 Связь
FIELD_MAP.update({
    "skype": ("📞", "Skype"),
    "skype_num": ("📞", "Skype номер"),

})

    # 🚬 Привычки
FIELD_MAP.update({
    "smoker": ("🚬", "Курильщик"),

})

    # 🆔 Идентификаторы
FIELD_MAP.update({
    "smpers_id": ("🆔", "SMPERS ID"),

})

    # 📩 Сообщения / SMS
FIELD_MAP.update({
    "sms": ("📩", "SMS"),
    "sms_id": ("🆔", "ID SMS"),
    "sms_price": ("💵", "Стоимость SMS"),

})

    # 👤 Отправители
FIELD_MAP.update({
    "sndr_name": ("📛", "Имя отправителя"),

})

    # 🌍 Коды / классификаторы
FIELD_MAP.update({
    "soato": ("🌍", "SOATO код"),
    "soato_decode": ("📄", "Расшифровка SOATO"),

})

    # 🌐 Социальные сети / контакты
FIELD_MAP.update({
    "soc_links": ("🔗", "Соцсети (ссылки)"),
    "social_card": ("💳", "Социальная карта"),
    "social_card_moscow": ("💳", "Социальная карта (Москва)"),
    "social_contact": ("👥", "Социальный контакт"),
    "social_id": ("🆔", "ID соцсети"),
    "social_links": ("🔗", "Социальные ссылки"),
    "social_profiles": ("👥", "Социальные профили"),
    "social_status": ("📊", "Социальный статус"),
    "social_support_records_count": ("📊", "Количество соц. поддержек"),
    "social_type": ("📊", "Тип социальной записи"),
    "socials": ("👥", "Соцсети"),

})

    # ✅ Решения / статусы
FIELD_MAP.update({
    "solution": ("✅", "Решение"),
    "sort": ("🔢", "Сортировка"),

})

    # 🔔 Уведомления
FIELD_MAP.update({
    "sound_notification": ("🔔", "Звуковое уведомление"),

})

    # 🌐 Источники
FIELD_MAP.update({
    "source": ("🌐", "Источник"),

})

    # 📊 Спам
FIELD_MAP.update({
    "spam_count": ("🚫", "Количество спама"),

})

    # 🏷️ Специальные отметки
FIELD_MAP.update({
    "special_designation": ("🏷️", "Специальное назначение"),
    "special_marks": ("🏷️", "Особые отметки"),
    "special_sign": ("🏷️", "Специальный знак"),
    "speciality": ("💼", "Специальность"),
    "specialty_id": ("🆔", "ID специальности"),

})

    # 👨‍👩‍👧‍👦 Семья
FIELD_MAP.update({
    "spouse": ("💍", "Супруг/супруга"),
    "spouse_birth_date": ("📅", "Дата рождения супруга"),
    "spouse_full_name": ("📛", "ФИО супруга"),
    "spouse_gender": ("⚧", "Пол супруга"),
    "wife": ("💍", "Жена"),

})

    # 📑 Причины / результаты (PDL)
FIELD_MAP.update({
    "spr_reason_PDL": ("ℹ️", "Причина PDL"),
    "spr_reason_PDL_v2": ("ℹ️", "Причина PDL v2"),
    "spr_reason_gr_PDL_v2": ("ℹ️", "Причина группы PDL v2"),
    "spr_result_PDL": ("📊", "Результат PDL"),

})

    # 📧 SSO / сервисы
FIELD_MAP.update({
    "srv": ("🛠️", "Сервис"),
    "sso_email": ("📧", "SSO Email"),
    "sso_region": ("🌍", "SSO Регион"),

})

    # 👔 Персонал
FIELD_MAP.update({
    "staff_dat_in": ("📅", "Дата приёма на работу"),
    "staff_dat_out": ("📅", "Дата увольнения"),

})

    # ⭐ Рейтинги
FIELD_MAP.update({
    "stars_num": ("⭐", "Количество звёзд"),

})

    # 📅 Даты начала
FIELD_MAP.update({
    "start_date": ("📅", "Дата начала"),
    "start_living_date": ("📅", "Дата начала проживания"),
    "start_time": ("⏰", "Время начала"),

})

    # 💵 Статистика цен
FIELD_MAP.update({
    "stat_base_price": ("💵", "Базовая цена"),
    "stat_price": ("💵", "Цена"),

})

    # 🌍 Статусы / состояния
FIELD_MAP.update({
    "state": ("🌍", "Штат / регион"),
    "status_audio": ("🎵", "Аудио статус"),
    "status_comment": ("💬", "Комментарий статуса"),
    "status_detail": ("📄", "Детали статуса"),
    "status_pay": ("💳", "Статус оплаты"),
    "status_text": ("💬", "Текст статуса"),
    "statuses_count": ("🔢", "Количество статусов"),

})

    # 🎮 Игры / Steam
FIELD_MAP.update({
    "steam": ("🎮", "Steam"),
    "steam_id": ("🆔", "Steam ID"),

})

    # 🚗 Авто
FIELD_MAP.update({
    "steering_wheel": ("🛞", "Руль"),

})

    # ⏰ Время
FIELD_MAP.update({
    "stop_time": ("⏰", "Время остановки"),

})

    # 🏪 Магазины
FIELD_MAP.update({
    "storeName": ("🏪", "Название магазина"),
    "store_code": ("🔢", "Код магазина"),
    "store_number": ("🔢", "Номер магазина"),

})

    # 🔒 Хэши
FIELD_MAP.update({
    "stored_hash": ("🔑", "Сохранённый хэш"),

})

    # 🔥 Серии / streak
FIELD_MAP.update({
    "streak": ("🔥", "Серия (streak)"),

})

    # 🏠 Адреса / улицы
FIELD_MAP.update({
    "street": ("🚏", "Улица"),
    "street1": ("🚏", "Улица 1"),
    "street2": ("🚏", "Улица 2"),
    "streetAddress": ("🏠", "Адрес"),
    "street_addresses": ("🏠", "Адреса"),

})

    # 📑 Документы
FIELD_MAP.update({
    "strkhovoi_nomer": ("📑", "Страховой номер"),
    "sts": ("📑", "СТС"),

})

    # 🎓 Учёба
FIELD_MAP.update({
    "student_category": ("🎓", "Категория студента"),
    "study": ("🎓", "Учёба"),
    "study_group": ("👥", "Учебная группа"),
    "subcategory": ("📂", "Подкатегория"),
    "subdivision_code": ("🔢", "Код подразделения"),

})

    # 📚 Образование / предметы
FIELD_MAP.update({
    "subject": ("📚", "Предмет"),

})

    # 📩 Подписки
FIELD_MAP.update({
    "subscribe_sms": ("📩", "Подписка на SMS"),
    "subscription": ("📝", "Подписка"),
    "subscriptionExpiresAt": ("📅", "Окончание подписки"),
    "subsection": ("📂", "Подраздел"),

})

    # 💵 Суммы
FIELD_MAP.update({
    "sum": ("💵", "Сумма"),
    "sum_invest": ("💵", "Сумма инвестиций"),
    "sum_order": ("💵", "Сумма заказа"),
    "sum_payments": ("💵", "Сумма платежей"),
    "summ": ("💵", "Сумма"),
    "summa": ("💵", "Сумма"),

})

    # 🏢 Организации
FIELD_MAP.update({
    "supplydivision": ("🏢", "Подразделение снабжения"),

})

    # 📛 Фамилии
FIELD_MAP.update({
    "surname": ("📛", "Фамилия"),
    "surname_lat": ("📛", "Фамилия (латиница)"),

})

    # 📅 Даты
FIELD_MAP.update({
    "suspended_at": ("📅", "Дата приостановки"),
    "sv_date": ("📅", "Дата СВ"),
    "sv_number": ("🔢", "Номер СВ"),
    "sv_reg": ("📑", "Регистрация СВ"),
    "svideteregistration_authority": ("🏢", "Орган регистрации свидетельства"),

})

    # 🎲 Лотереи
FIELD_MAP.update({
    "sweepstakes": ("🎲", "Лотерея / розыгрыш"),

})

    # 🔄 Синхронизация
FIELD_MAP.update({
    "sync_status": ("🔄", "Статус синхронизации"),

})

    # 🔢 Системные номера
FIELD_MAP.update({
    "sys_number": ("🔢", "Системный номер"),
    "system_number": ("🔢", "Системный номер"),
    "system_products_unloaded": ("📦", "Выгруженные продукты"),

})

    # 📊 Таблицы / теги
FIELD_MAP.update({
    "tab": ("📑", "Вкладка"),
    "table": ("📊", "Таблица"),
    "tag": ("🏷️", "Тег"),
    "tag_id": ("🆔", "ID тега"),
    "tags": ("🏷️", "Теги"),

})

    # 💵 Тарифы
FIELD_MAP.update({
    "tariff": ("💵", "Тариф"),

})

    # ✅ Задачи
FIELD_MAP.update({
    "task_completed": ("✅", "Задача выполнена"),

})

    # 🎨 Особенности
FIELD_MAP.update({
    "tattoo": ("🎨", "Татуировка"),

})

    # 📑 Документы
FIELD_MAP.update({
    "tech_passport": ("📑", "Технический паспорт"),

})

    # 🛠️ Навыки
FIELD_MAP.update({
    "tech_skills": ("🛠️", "Технические навыки"),
    "technology": ("💻", "Технология"),

})

    # 📡 Связь
FIELD_MAP.update({
    "telecom_operator": ("📡", "Оператор связи"),
    "telecom_operator_region": ("🌍", "Регион оператора"),

})

    # 📱 Telegram
FIELD_MAP.update({
    "telegram": ("📱", "Telegram"),
    "telegram_chat_id": ("💬", "Telegram Chat ID"),
    "telegram_id": ("🆔", "Telegram ID"),
    "telegram_notification": ("🔔", "Уведомления Telegram"),

})

    # 📞 Телефон
FIELD_MAP.update({
    "telephoneNumber": ("📞", "Телефон"),

})

    # 📮 Почта
FIELD_MAP.update({
    "temp_postal_code": ("📮", "Временный индекс"),

})

    # 🏠 Адрес
FIELD_MAP.update({
    "temporary_address": ("🏠", "Временный адрес"),

})

    # 📅 Завершение
FIELD_MAP.update({
    "termination": ("📅", "Дата завершения"),

})

    # 🏢 Территории
FIELD_MAP.update({
    "territorial_department": ("🏢", "Территориальный отдел"),
    "territory": ("🌍", "Территория"),

})

    # 🧪 Тесты
FIELD_MAP.update({
    "test": ("🧪", "Тест"),

})

    # 📄 Текст
FIELD_MAP.update({
    "text": ("📄", "Текст"),

})

    # 👤 Telegram (имя)
FIELD_MAP.update({
    "tg_name": ("📛", "Имя в Telegram"),

})

    # 🙏 Благодарности
FIELD_MAP.update({
    "thanked": ("🙏", "Благодарность"),

})

    # 📞 Звонки
FIELD_MAP.update({
    "the_call": ("📞", "Звонок"),

})

    # 🌟 Прочее
FIELD_MAP.update({
    "the_create_goodness": ("✨", "Создание добра"),
    "the_your_code": ("🔑", "Ваш код"),

})

    # 🎨 Темы
FIELD_MAP.update({
    "theme": ("🎨", "Тема"),
})

    # 💬 Темы / обсуждения
FIELD_MAP.update({
    "thread_count": ("💬", "Количество тредов"),
    "threadnum": ("💬", "Номер треда"),
    "threads": ("💬", "Треды / обсуждения"),

})

    # 🎟️ Билеты
FIELD_MAP.update({
    "ticket_form": ("🎟️", "Форма билета"),
    "ticket_sale_date": ("📅", "Дата продажи билета"),
    "ticket_sale_time": ("⏰", "Время продажи билета"),
    "tickets": ("🎟️", "Билеты"),

})

    # ⏰ Время
FIELD_MAP.update({
    "time": ("⏰", "Время"),
    "time_branch_client": ("⏰", "Время клиента филиала"),
    "time_created": ("📅", "Дата создания"),
    "time_future_delivery": ("📅", "Дата будущей доставки"),
    "time_left": ("⏳", "Оставшееся время"),
    "time_zone": ("🌍", "Часовой пояс"),
    "time_zone_offset": ("🌍", "Смещение часового пояса"),
    "timestamp": ("⏰", "Метка времени"),
    "timestamp_x": ("⏰", "Метка времени X"),
    "timezapisi": ("📅", "Дата записи"),
    "timezone": ("🌍", "Часовой пояс"),
    "timezone_offset": ("🌍", "Смещение часового пояса"),
    "timezoneoffset": ("🌍", "Смещение часового пояса"),

})

    # 💳 Финансы / налоги
FIELD_MAP.update({
    "tin_of_an_individual": ("💳", "ИНН физлица"),

})

    # 📄 Заголовки / названия
FIELD_MAP.update({
    "title": ("📄", "Заголовок"),
    "tokens": ("🔑", "Токены"),
    "tokensPaid": ("💵", "Оплаченные токены"),

})

    # 📊 Итоги / суммы
FIELD_MAP.update({
    "total": ("📊", "Итого"),
    "total_amount": ("💵", "Общая сумма"),
    "total_assets": ("💰", "Общие активы"),
    "total_earning": ("💰", "Общий доход"),
    "total_order_amount": ("💵", "Сумма заказов"),
    "total_paid": ("💵", "Оплачено всего"),
    "total_payments": ("💵", "Всего платежей"),
    "total_price": ("💵", "Общая цена"),
    "total_sum": ("💵", "Общая сумма"),
    "total_xp": ("⭐", "Опыт (XP)"),

})

    # 🌍 География
FIELD_MAP.update({
    "town": ("🏙️", "Город"),
    "track_number": ("🔢", "Трек-номер"),
    "tracking_number": ("🔢", "Номер отслеживания"),

})

    # 🚆 Транспорт
FIELD_MAP.update({
    "train": ("🚆", "Поезд"),
    "train_number": ("🚆", "Номер поезда"),

})

    # 📅 Транзакции
FIELD_MAP.update({
    "transaction_date": ("📅", "Дата транзакции"),

})

    # 👤 Переводчики / путешествия
FIELD_MAP.update({
    "translator_type": ("🌐", "Тип переводчика"),
    "traveler": ("🧳", "Путешественник"),

})

    # 🏆 Награды
FIELD_MAP.update({
    "trophy_points": ("🏆", "Очки трофеев"),

})

    # 📺 Медиа
FIELD_MAP.update({
    "tv": ("📺", "Телевидение"),

})

    # 🐦 Twitter
FIELD_MAP.update({
    "twitter": ("🐦", "Twitter"),
    "twitter.id": ("🆔", "Twitter ID"),
    "twitter.imgUrl": ("🖼️", "Twitter аватар"),
    "twitter.nickName": ("📛", "Twitter ник"),
    "twitter_id": ("🆔", "Twitter ID"),
    "twitterid": ("🆔", "Twitter ID"),

})

    # 📑 Типы
FIELD_MAP.update({
    "type": ("📑", "Тип"),
    "type_of_bodyva": ("🚗", "Тип кузова"),
    "type_of_crime": ("⚖️", "Тип преступления"),
    "type_of_educational_institution": ("🏫", "Тип учебного заведения"),
    "type_of_operation": ("⚙️", "Тип операции"),
    "type_of_unit": ("📦", "Тип единицы"),

})

    # 🏠 Адреса (u_)
FIELD_MAP.update({
    "u_house_id": ("🏠", "ID дома"),
    "u_office": ("🏢", "Офис"),

})

    # 📑 Документы / удостоверения
FIELD_MAP.update({
    "uder_records_count": ("📊", "Количество записей УДЕР"),
    "udost": ("🛂", "Удостоверение"),

})

    # 🌍 UF поля
FIELD_MAP.update({
    "uf_country": ("🌍", "Страна UF"),
    "uf_region": ("🌍", "Регион UF"),
    "uf_spec": ("📑", "Специальность UF"),
    "uf_work_position": ("💼", "Должность UF"),
    "uf_workpost": ("💼", "Работа UF"),

})

    # 🆔 Пользователи
FIELD_MAP.update({
    "uid": ("🆔", "UID"),
    "uld...": ("🏠", "Адрес (uld...)"),
    "unbans": ("✅", "Разбаны"),
    "unconfirmed_email": ("📧", "Неподтверждённый email"),
    "unconfirmed_phone": ("📞", "Неподтверждённый телефон"),
    "unique_jumps": ("🔢", "Уникальные переходы"),
    "unit": ("📦", "Единица"),
    "unitpayId": ("🆔", "UnitPay ID"),

})

    # 🎓 Университеты
FIELD_MAP.update({
    "universities": ("🎓", "Университеты"),
    "university": ("🎓", "Университет"),
    "university_name": ("🎓", "Название университета"),

})

    # ⚖️ Прочее
FIELD_MAP.update({
    "unladen_weight": ("⚖️", "Масса без нагрузки"),
    "unn": ("🆔", "УНН"),

})

    # 📩 Сообщения
FIELD_MAP.update({
    "unread_messages": ("📩", "Непрочитанные сообщения"),
    "unread_privms_count": ("📩", "Непрочитанные личные сообщения"),

})

    # 📅 Подписки / статусы
FIELD_MAP.update({
    "unsubscribed_at": ("📅", "Дата отписки"),
    "unverified_email": ("📧", "Неподтверждённый email"),

})

    # 🔄 Обновления
FIELD_MAP.update({
    "update_batch_no": ("🔢", "Номер пакета обновления"),
    "update_date": ("📅", "Дата обновления"),
    "updated": ("📅", "Обновлено"),
    "updated_at": ("📅", "Дата обновления"),
    "updated_date": ("📅", "Дата обновления"),

})

    # 👤 Пользователи
FIELD_MAP.update({
    "upgrade_username": ("👤", "Обновлённый логин"),
    "upload_products": ("📦", "Загруженные товары"),
    "uri": ("🔗", "URI"),
    "url": ("🔗", "URL"),

})

    # 📊 Использование
FIELD_MAP.update({
    "usage_target": ("🎯", "Цель использования"),

})

    # 👤 Пользователи (user-)
FIELD_MAP.update({
    "user-agent": ("💻", "User-Agent"),
    "userPrincipalName": ("👤", "UPN"),
    "userType": ("👤", "Тип пользователя"),
    "user_activation_type": ("⚙️", "Тип активации"),
    "user_agent": ("💻", "User Agent"),
    "user_country": ("🌍", "Страна пользователя"),
    "user_group": ("👥", "Группа пользователя"),
    "user_group_id": ("🆔", "ID группы пользователя"),
    "user_hash": ("🔑", "Хэш пользователя"),
    "user_id": ("🆔", "ID пользователя"),
    "user_info": ("📄", "Инфо пользователя"),
    "user_ip": ("💻", "IP пользователя"),
    "user_language": ("🌐", "Язык пользователя"),
    "user_phone": ("📞", "Телефон пользователя"),
    "user_props": ("⚙️", "Свойства пользователя"),
    "user_spec": ("📑", "Специальность пользователя"),
    "user_state": ("🌍", "Регион пользователя"),
    "user_title": ("📛", "Заголовок пользователя"),
    "user_type": ("👤", "Тип пользователя"),
    "userid": ("🆔", "UserID"),
    "usernotes": ("📝", "Заметки пользователя"),
    "usertitle": ("📛", "Заголовок пользователя"),
})

    # 💬 Темы / обсуждения
FIELD_MAP.update({

})

    # 🎟️ Билеты
FIELD_MAP.update({

})

    # ⏰ Время
FIELD_MAP.update({

})

    # 💳 Финансы / налоги
FIELD_MAP.update({

})

    # 📄 Заголовки / названия
FIELD_MAP.update({

})

    # 📊 Итоги / суммы
FIELD_MAP.update({

})

    # 🌍 География
FIELD_MAP.update({

})

    # 🚆 Транспорт
FIELD_MAP.update({

})

    # 📅 Транзакции
FIELD_MAP.update({

})

    # 👤 Переводчики / путешествия
FIELD_MAP.update({

})

    # 🏆 Награды
FIELD_MAP.update({

})

    # 📺 Медиа
FIELD_MAP.update({

})

    # 🐦 Twitter
FIELD_MAP.update({

})

    # 📑 Типы
FIELD_MAP.update({

})

    # 🏠 Адреса (u_)
FIELD_MAP.update({

})

    # 📑 Документы / удостоверения
FIELD_MAP.update({

})

    # 🌍 UF поля
FIELD_MAP.update({

})

    # 🆔 Пользователи
FIELD_MAP.update({

})

    # 🎓 Университеты
FIELD_MAP.update({

})

    # ⚖️ Прочее
FIELD_MAP.update({

})

    # 📩 Сообщения
FIELD_MAP.update({

})

    # 📅 Подписки / статусы
FIELD_MAP.update({

})

    # 🔄 Обновления
FIELD_MAP.update({

})

    # 👤 Пользователи
FIELD_MAP.update({

})

    # 📊 Использование
FIELD_MAP.update({

})

    # 👤 Пользователи (user-)
FIELD_MAP.update({
    "ussr_ww2_awards_flag": ("🏅", "Награды ВОВ (флаг)"),

})

    # ⚙️ Утилиты / системные
FIELD_MAP.update({
    "util": ("⚙️", "Утилита"),

})

    # 📊 UTM-метки (маркетинг)
FIELD_MAP.update({
    "utm_campaign": ("📈", "UTM Кампания"),
    "utm_keyword": ("🔑", "UTM Ключевое слово"),
    "utm_medium": ("📊", "UTM Medium"),
    "utm_source": ("🌐", "UTM Источник"),
    "utm_term": ("🔎", "UTM Термин"),

})

    # 🆔 Уникальные идентификаторы
FIELD_MAP.update({
    "uuid": ("🆔", "UUID"),
    "uuid_protection": ("🛡️", "UUID защита"),
    "uuid_sberbank": ("🏦", "UUID Сбербанк"),

})

    # 🌴 Отпуск
FIELD_MAP.update({
    "vacation": ("🌴", "Отпуск"),
    "vacation_ends_at": ("📅", "Окончание отпуска"),
    "vacation_starts_at": ("📅", "Начало отпуска"),

})

    # 📅 Сроки / валидность
FIELD_MAP.update({
    "validity": ("📅", "Срок действия"),

})

    # 📊 Значения
FIELD_MAP.update({
    "value": ("🔢", "Значение"),
    "value_hunter": ("🎯", "Охотник за ценностью"),

})

    # 💳 Виртуальные карты
FIELD_MAP.update({
    "vc_sale": ("💳", "Продажа VC"),
    "vc_take": ("💳", "Получение VC"),

})

    # 🚗 Транспорт
FIELD_MAP.update({
    "vehicle": ("🚗", "Транспортное средство"),
    "vehicle_passport": ("📑", "Паспорт ТС"),
    "vehicle_passport_date": ("📅", "Дата паспорта ТС"),

})

    # 🏭 Производители / поставщики
FIELD_MAP.update({
    "vendor": ("🏭", "Поставщик / производитель"),

})

    # ⚖️ Судебные решения
FIELD_MAP.update({
    "verdict": ("⚖️", "Вердикт"),
    "verdict_date": ("📅", "Дата вердикта"),

})

    # ✅ Верификация
FIELD_MAP.update({
    "verification_code_can_use": ("🔑", "Код верификации (можно использовать)"),
    "verification_code_sended_at": ("📅", "Дата отправки кода"),
    "verificator_comment": ("💬", "Комментарий верификатора"),
    "verified": ("✅", "Верифицировано"),
    "verify_code": ("🔑", "Код верификации"),
    "veritication_code": ("🔑", "Код верификации (опечатка)"),

})

    # 📅 Прочее
FIELD_MAP.update({
    "vidzap": ("📹", "Видеозапись"),

})

    # 👀 Просмотры
FIELD_MAP.update({
    "view_count": ("👀", "Количество просмотров"),
    "viewed": ("👀", "Просмотрено"),
    "views": ("👀", "Просмотры"),

})

    # 🚗 VIN
FIELD_MAP.update({

})

    # ⚖️ Нарушения
FIELD_MAP.update({
    "violation": ("⚠️", "Нарушение"),
    "violation_date": ("📅", "Дата нарушения"),
    "violation_flat": ("🏢", "Квартира нарушения"),
    "violation_house": ("🏠", "Дом нарушения"),
    "violation_place": ("📍", "Место нарушения"),
    "violation_street": ("🚏", "Улица нарушения"),

})

    # ⭐ VIP
FIELD_MAP.update({
    "vip": ("⭐", "VIP"),
    "vip_fio": ("📛", "ФИО VIP"),
    "vip_post": ("🏢", "Должность VIP"),

})

    # 🛂 Визы
FIELD_MAP.update({
    "visa": ("🛂", "Виза"),
    "visa_exist": ("🛂", "Виза существует"),
    "visa_from_date": ("📅", "Дата начала визы"),
    "visa_number": ("🔢", "Номер визы"),
    "visa_period": ("📅", "Срок визы"),
    "visa_premium_exist": ("💳", "Премиальная виза"),
    "visa_price_stored": ("💵", "Стоимость визы"),
    "visa_to_date": ("📅", "Дата окончания визы"),
    "visa_type": ("📑", "Тип визы"),

})

    # 👁️ Видимость
FIELD_MAP.update({
    "visible": ("👁️", "Видимость"),
    "visit_type": ("📊", "Тип визита"),

})

    # 🌐 VK / ВКонтакте
FIELD_MAP.update({
    "vk": ("🌐", "ВКонтакте"),
    "vk_birth_date": ("📅", "Дата рождения VK"),
    "vk_email": ("📧", "Email VK"),
    "vk_gender": ("⚧", "Пол VK"),
    "vk_id": ("🆔", "VK ID"),
    "vk_name": ("📛", "Имя VK"),
    "vk_token": ("🔑", "VK токен"),
    "vk_username": ("👤", "Ник VK"),
    "vklastid": ("🆔", "VK Last ID"),
    "vkontakte": ("🌐", "ВКонтакте"),
    "vkontakte.imgUrl": ("🖼️", "Аватар VK"),
    "vkontakte.nickName": ("📛", "Ник VK"),
    "vkontakte_id": ("🆔", "VK ID"),

})

    # 🗳️ Голоса
FIELD_MAP.update({
    "votes": ("🗳️", "Голоса"),

})

    # 🚗 Водительское удостоверение
FIELD_MAP.update({
    "vu_given_date": ("📅", "Дата выдачи ВУ"),
    "vu_num": ("🔢", "Номер ВУ"),
    "vu_seria": ("🛂", "Серия ВУ"),

})

    # 🚆 Транспорт
FIELD_MAP.update({
    "wagon_number": ("🚆", "Номер вагона"),

})

    # 👔 Работа / вакансии
FIELD_MAP.update({
    "want_position": ("💼", "Желаемая должность"),
    "want_receive_info": ("ℹ️", "Хочу получать информацию"),
    "want_type_name": ("📑", "Желаемый тип"),

})

    # ⚠️ Предупреждения
FIELD_MAP.update({
    "warnCount": ("⚠️", "Количество предупреждений"),
    "warn_level": ("⚠️", "Уровень предупреждений"),
    "warning_points": ("⚠️", "Баллы предупреждений"),

})

    # ⚖️ Банкротство / регистрация
FIELD_MAP.update({
    "was_declared_as_bankrupt": ("⚖️", "Признан банкротом"),
    "was_registered_in": ("🗓️", "Был зарегистрирован в"),

})

    # 📦 Статусы
FIELD_MAP.update({
    "waystatus_ccode": ("📊", "Код статуса Way"),

})

    # 💳 WebMoney
FIELD_MAP.update({
    "webmoney_id": ("💳", "WebMoney ID"),
    "wmr_wallet": ("👛", "WMR кошелёк"),

})

    # 🌐 Сайты
FIELD_MAP.update({
    "website": ("🌐", "Сайт"),
    "website_title": ("📄", "Заголовок сайта"),
    "website_url": ("🔗", "URL сайта"),
    "websites": ("🌐", "Сайты"),

})

    # ⚖️ Вес
FIELD_MAP.update({
    "weight": ("⚖️", "Вес"),

})

    # 📑 Полисы
FIELD_MAP.update({
    "where_the_policy_was_issued": ("📑", "Где выдан полис"),

})

    # 🔑 Доступ
FIELD_MAP.update({
    "who_access_mult": ("👥", "Кто имеет доступ"),

})

    # 👩‍❤️‍👨 Семья
FIELD_MAP.update({

})

    # 📅 Финансы
FIELD_MAP.update({
    "withdrawal_date": ("📅", "Дата вывода средств"),

})

    # 📧 Почта
FIELD_MAP.update({
    "wo_email": ("📧", "WO Email"),
    "wo_sms": ("📩", "WO SMS"),

})

    # 👔 Работа
FIELD_MAP.update({
    "work": ("💼", "Работа"),
    "work_additionally": ("💼", "Доп. работа"),
    "work_address": ("🏠", "Адрес работы"),
    "work_city": ("🏙️", "Город работы"),
    "work_company": ("🏢", "Компания"),
    "work_country": ("🌍", "Страна работы"),
    "work_department": ("🏢", "Отдел"),
    "work_email": ("📧", "Рабочий email"),
    "work_fax": ("📠", "Рабочий факс"),
    "work_flag": ("✅", "Флаг работы"),
    "work_info": ("📄", "Инфо о работе"),
    "work_inn": ("💳", "ИНН работодателя"),
})

    # 👔 Работа (продолжение)
FIELD_MAP.update({
    "work_logo": ("🖼️", "Логотип компании"),
    "work_mailbox": ("📮", "Рабочий почтовый ящик"),
    "work_notes": ("📝", "Заметки о работе"),
    "work_pager": ("📟", "Пейджер"),
    "work_phone": ("📞", "Рабочий телефон"),
    "work_phones": ("📞", "Рабочие телефоны"),
    "work_place": ("🏢", "Место работы"),
    "work_position": ("💼", "Должность"),
    "work_position_2": ("💼", "Должность 2"),
    "work_profile": ("👤", "Профиль работы"),
    "work_schedule": ("📅", "График работы"),
    "work_site": ("🌐", "Сайт компании"),
    "work_state": ("🌍", "Регион работы"),
    "work_street": ("🚏", "Улица работы"),
    "work_time": ("⏰", "Время работы"),
    "work_www": ("🌐", "Сайт работы"),
    "work_zip": ("📮", "Индекс работы"),
    "workplace": ("🏢", "Рабочее место"),
    "works": ("💼", "Работы"),
    "works_email": ("📧", "Рабочий email"),
    "works_from": ("📅", "Работает с"),
    "works_in_organization_id": ("🆔", "ID организации"),

})

    # 📊 Репутация / XF
FIELD_MAP.update({
    "xf_bdreputation_given": ("⭐", "Выданная репутация XF"),

})

    # ⚙️ Доп. поля
FIELD_MAP.update({
    "xfields": ("⚙️", "Доп. поля"),

})

    # 🆔 XML / ID
FIELD_MAP.update({
    "xml_id": ("🆔", "XML ID"),

})

    # 🌐 Почта / сервисы
FIELD_MAP.update({
    "yahoo": ("📧", "Yahoo"),
    "yandex_id": ("🆔", "Яндекс ID"),
    "yandex_money": ("💳", "Яндекс.Деньги"),
    "yandex_public_id": ("🆔", "Яндекс Public ID"),
    "yandex_reviews_link": ("🔗", "Ссылка на отзывы Яндекс"),
    "yandex_uid": ("🆔", "Яндекс UID"),
    "yandex_wallet": ("👛", "Яндекс Кошелёк"),

})

    # 📅 Годы
FIELD_MAP.update({
    "year": ("📅", "Год"),
    "year_of_application": ("📅", "Год подачи"),
    "year_of_issue": ("📅", "Год выпуска"),
    "year_of_manufacture": ("📅", "Год производства"),
    "year_release": ("📅", "Год релиза"),

})

    # 📧 Мессенджеры
FIELD_MAP.update({
    "yim": ("📧", "Yahoo Messenger"),

})

    # ✅ Выборы / опросы
FIELD_MAP.update({
    "your_choice": ("✅", "Ваш выбор"),
    "your_vector": ("➡️", "Ваш вектор"),

})

    # ▶️ YouTube
FIELD_MAP.update({
    "youtube": ("▶️", "YouTube"),

})

    # 📮 Индексы
FIELD_MAP.update({
    "zip": ("📮", "ZIP"),
    "zipcode": ("📮", "ZIP код"),

})

    # 🌍 Зоны
FIELD_MAP.update({
    "zone_id": ("🆔", "ID зоны"),

})

    # 📑 Документы (русские ключи)
FIELD_MAP.update({
    "Документ ранее": ("📑", "Документ ранее"),
    "ЛИТЕРА КВАРТИРЫ": ("🏢", "Литера квартиры"),
    "Паспорт passport_number": ("🛂", "Номер паспорта"),
    "Паспорт passport_serie": ("🛂", "Серия паспорта"),
    "Помещение": ("🚪", "Помещение"),

})

    # 👤 Имена (с артефактами)
FIELD_MAP.update({
    "﻿firstname": ("📛", "Имя"),
    "﻿name": ("📛", "Имя"),
})

    # 🔐 Безопасность / 3DS
FIELD_MAP.update({
    "3ds": ("🔐", "3DS аутентификация"),

})

    # 💵 Финансы / суммы
FIELD_MAP.update({
    "amount_of_payments": ("💵", "Сумма платежей"),
    "amount_pay_monthly_credits": ("💳", "Ежемесячные кредиты"),
    "amount_pay_monthly_loans": ("💳", "Ежемесячные займы"),
    "amount_total_other_obligations": ("💵", "Общая сумма обязательств"),

})

    # ⚠️ Ошибки
FIELD_MAP.update({
    "addErrorMsg": ("⚠️", "Доп. сообщение об ошибке"),
    "addStatus": ("📊", "Доп. статус"),

})

    # 📅 Сессии / даты
FIELD_MAP.update({
    "FirstSessionDay": ("📅", "Первая сессия"),
    "activation_date": ("📅", "Дата активации"),
    "admission_date": ("📅", "Дата приёма"),
    "allowance_date": ("📅", "Дата пособия"),
    "assign_date": ("📅", "Дата назначения"),
    "auth_count": ("🔢", "Количество авторизаций"),
    "away_date": ("📅", "Дата отъезда"),
    "back_card_number": ("💳", "Номер обратной карты"),
    "back_qiwi_phone": ("📱", "Qiwi телефон (обратный)"),
    "back_user_wmp": ("👛", "WMP кошелёк"),
    "back_user_wmr": ("👛", "WMR кошелёк"),
    "back_user_wmz": ("👛", "WMZ кошелёк"),
    "back_webmoney_wmid": ("💳", "WMID WebMoney"),
    "back_yd_account_id": ("💳", "Яндекс.Деньги ID"),

})

    # 👤 Имена
FIELD_MAP.update({
    "abbreviated_name_licensee": ("📛", "Сокращённое имя лицензиата"),

})

    # ⚡ Транспорт
FIELD_MAP.update({

})

    # 🆔 Идентификаторы
FIELD_MAP.update({
    "_id": ("🆔", "ID"),
    "PIN_kg": ("🔑", "PIN (КГ)"),
    "PNOMZ": ("🆔", "PNOMZ"),

})

    # 📍 Локации
FIELD_MAP.update({
    "accident_place": ("📍", "Место происшествия"),
    "actual_address": ("🏠", "Фактический адрес"),
    "actual_district": ("🌍", "Фактический район"),
    "actual_flat": ("🏢", "Фактическая квартира"),
    "actual_house": ("🏠", "Фактический дом"),
    "actual_region": ("🌍", "Фактический регион"),
    "actual_street": ("🚏", "Фактическая улица"),

})

    # 📑 Заказы
FIELD_MAP.update({
    "OrderNumber": ("🧾", "Номер заказа"),

})

    # 📄 Общие поля
FIELD_MAP.update({
    "about": ("📄", "Описание"),
    "aboxactivate": ("⚙️", "Активация abox"),
    "accept_language": ("🌐", "Язык"),
    "access": ("🔑", "Доступ"),

})

    # 📅 События
FIELD_MAP.update({
    "accident_date": ("📅", "Дата происшествия"),

})

    # 🏦 Аккаунты
FIELD_MAP.update({
    "account_date": ("📅", "Дата счёта"),
    "account_district": ("🌍", "Район счёта"),
    "account_owner": ("👤", "Владелец счёта"),
    "accounts": ("🏦", "Счета"),

})

    # 🏦 Банки / acquiring
FIELD_MAP.update({
    "acquiring_title": ("🏦", "Acquiring"),
    "bank": ("🏦", "Банк"),
    "bank_account": ("🏦", "Банковский счёт"),
    "bank_card_exist": ("💳", "Банковская карта существует"),
    "bank_country": ("🌍", "Страна банка"),
    "bank_name": ("🏦", "Название банка"),
    "bank_office": ("🏢", "Офис банка"),
    "bank_payment_number": ("🔢", "Номер платежа"),

})

# 📊 Активности
FIELD_MAP.update({
    "act": ("📄", "Акт"),
    "action": ("⚡", "Действие"),
    "actionStatus": ("📊", "Статус действия"),
    "activities": ("📊", "Активности"),
    "activity": ("📊", "Активность"),
    "activity_type": ("📊", "Тип активности"),
})

# 🏠 Адреса
FIELD_MAP.update({
    "address ранее": ("🏠", "Адрес (ранее)"),
    "address1": ("🏠", "Адрес 1"),
    "address2": ("🏠", "Адрес 2"),
    "address_1": ("🏠", "Адрес 1"),
    "address_2": ("🏠", "Адрес 2"),
    "address_3": ("🏠", "Адрес 3"),
    "address_4": ("🏠", "Адрес 4"),
    "address_5": ("🏠", "Адрес 5"),
    "address_7": ("🏠", "Адрес 7"),
    "address_additional": ("🏠", "Доп. адрес"),
    "address_additionally": ("🏠", "Адрес дополнительно"),
    "address_code": ("🔢", "Код адреса"),
    "address_comment": ("💬", "Комментарий к адресу"),
    "address_complement": ("🏠", "Дополнение к адресу"),
    "address_confirmed": ("✅", "Адрес подтверждён"),
    "address_data_added_date": ("📅", "Дата добавления адреса"),
    "address_fact": ("🏠", "Фактический адрес"),
    "address_geo_lat": ("🌐", "Широта"),
    "address_geo_lon": ("🌐", "Долгота"),
    "address_line3": ("🏠", "Адрес (строка 3)"),
    "address_line4": ("🏠", "Адрес (строка 4)"),
    "address_metro": ("🚇", "Метро"),
    "address_of_corp": ("🏢", "Адрес корпорации"),
    "address_of_trustee": ("👤", "Адрес доверенного лица"),
    "address_place": ("📍", "Место адреса"),
    "address_real": ("🏠", "Реальный адрес"),
    "address_records": ("📑", "Записи адреса"),
    "address_text": ("📄", "Текст адреса"),
})

# 🏠 Адреса (продолжение)
FIELD_MAP.update({
    "address_type": ("📑", "Тип адреса"),
    "addresses": ("🏠", "Адреса"),
})

    # 👨‍💻 Админ
FIELD_MAP.update({
    "admin": ("👨‍💻", "Администратор"),
    "admin_notes": ("📝", "Заметки администратора"),

})

    # 📅 Даты
FIELD_MAP.update({

})

    # 📑 Прочее
FIELD_MAP.update({
    "adrro": ("🔹", "ADRRO"),
    "ads": ("📢", "Реклама"),
    "adverts": ("📢", "Объявления"),

})

    # 🎂 Возраст
FIELD_MAP.update({
    "age_2020": ("🎂", "Возраст (2020)"),

})

    # 👥 Люди
FIELD_MAP.update({
    "agent": ("👤", "Агент"),

})

    # 📑 Договоры
FIELD_MAP.update({
    "agr_id": ("🆔", "ID договора"),
    "agreed_at": ("📅", "Дата согласования"),
    "agreements": ("📑", "Соглашения"),

})

    # 🎯 Цели
FIELD_MAP.update({
    "aim": ("🎯", "Цель"),

})

    # ✈️ Авиа
FIELD_MAP.update({
    "air_conditioning": ("❄️", "Кондиционер"),
    "airline": ("✈️", "Авиакомпания"),

})

    # 🍷 Привычки
FIELD_MAP.update({
    "alcohol_consumption": ("🍷", "Употребление алкоголя"),

})

    # ⚙️ Алгоритмы
FIELD_MAP.update({
    "algorithm": ("⚙️", "Алгоритм"),

})

    # 📇 Контакты
FIELD_MAP.update({
    "all_contacts": ("📇", "Все контакты"),

})

    # 📊 Метрики
FIELD_MAP.update({
    "all_jumps": ("📊", "Все переходы"),
    "all_name": ("📛", "Все имена"),
    "all_on_board": ("🛳️", "Все на борту"),
    "all_price": ("💵", "Все цены"),

})

    # 📧 Подписки
FIELD_MAP.update({
    "allow_mail": ("📧", "Разрешить почту"),

})

    # 📅 Пособия
FIELD_MAP.update({
    "allowance_number": ("🔢", "Номер пособия"),

})

    # 🚑 Медицинское
FIELD_MAP.update({
    "ambulance": ("🚑", "Скорая помощь"),

})

    # 📊 Финансы
FIELD_MAP.update({

})

    # 🧪 Анализы
FIELD_MAP.update({
    "analyses": ("🧪", "Анализы"),

})

    # 📱 Android
FIELD_MAP.update({
    "android": ("🤖", "Android"),

})

    # 💳 Платежи
FIELD_MAP.update({
    "anonim_payment": ("💳", "Анонимный платёж"),

})

    # 🏢 Жильё
FIELD_MAP.update({
    "apartament": ("🏢", "Апартамент"),
    "apartment": ("🏢", "Квартира"),
    "apartment_office": ("🏢", "Офис в квартире"),
    "apartments": ("🏢", "Квартиры"),

})

    # 🌐 API
FIELD_MAP.update({
    "api_ip": ("💻", "API IP"),

})

    # 📱 Приложения
FIELD_MAP.update({
    "app": ("📱", "Приложение"),
    "appartment": ("🏢", "Апартаменты"),
    "appearance": ("👀", "Внешность"),

})

    # 👤 Заявители
FIELD_MAP.update({
    "applicant_birth_date": ("📅", "Дата рождения заявителя"),
    "applicant_full_name": ("📛", "ФИО заявителя"),
    "application_status": ("📊", "Статус заявки"),

})

    # 📧 Уведомления
FIELD_MAP.update({
    "appointments_notify_by_email": ("📧", "Уведомления о встречах"),

})

    # ✅ Авторизация
FIELD_MAP.update({

})

    # 🏥 Аптеки
FIELD_MAP.update({
    "apteka": ("🏥", "Аптека"),
    "apteka_address": ("🏥", "Адрес аптеки"),

})

    # 📦 Архив
FIELD_MAP.update({
    "archive": ("🗄️", "Архив"),

})

    # 🌍 Территории
FIELD_MAP.update({
    "area": ("🌍", "Область"),
    "area_area_id": ("🆔", "ID области"),

})

    # 💰 Финансы
FIELD_MAP.update({
    "arrears": ("💰", "Задолженность"),

})

    # ✈️ Прибытие
FIELD_MAP.update({
    "arrival": ("🛬", "Прибытие"),
    "arrival_airport": ("🛬", "Аэропорт прибытия"),
    "arrival_details": ("🛬", "Детали прибытия"),
    "arrival_place": ("📍", "Место прибытия"),
    "arrival_station": ("🚉", "Станция прибытия"),
    "arrival_time": ("⏰", "Время прибытия"),
    "arrived_from": ("🛫", "Прибыл из"),
    "arrived_to": ("🛬", "Прибыл в"),

})

    # 📄 Статьи
FIELD_MAP.update({
    "article": ("📄", "Статья"),
    "article_adm": ("⚖️", "Административная статья"),

})

    # 🏢 Компании
FIELD_MAP.update({
    "assign_company": ("🏢", "Назначенная компания"),
    "assigned_person": ("👤", "Назначенное лицо"),

})

    # 🔑 Авторизация
FIELD_MAP.update({
    "authCode": ("🔑", "Код авторизации"),

})

    # ✍️ Авторы
FIELD_MAP.update({
    "author": ("✍️", "Автор"),

})

    # 🎁 Бонусы
FIELD_MAP.update({
    "authorized_bonuses": ("🎁", "Авторизованные бонусы"),

})

    # 💵 Автофинансы
FIELD_MAP.update({
    "auto_money": ("💵", "Авто-деньги"),
    "auto_money_amount": ("💵", "Сумма авто-деньги"),

})

    # 🌍 Временные зоны
FIELD_MAP.update({
    "auto_time_zone": ("🌍", "Авто часовой пояс"),

})

    # 🖼️ Аватары
FIELD_MAP.update({

})

    # 📊 Средние значения
FIELD_MAP.update({
    "average_monthly_earnings": ("💵", "Средний доход в месяц"),
    "average_payment": ("💵", "Средний платёж"),
    "avg_sum": ("💵", "Средняя сумма"),

})

    # 📅 Даты
FIELD_MAP.update({

})

    # 🏅 Бейджи
FIELD_MAP.update({
    "badges": ("🏅", "Бейджи"),

})

    # ⚖️ Судебные исполнители
FIELD_MAP.update({
    "bailiff_department": ("🏢", "Отдел судебных приставов"),
    "bailiff_name": ("📛", "Имя пристава"),

})

    # 💰 Баланс
FIELD_MAP.update({
    "balance_currency": ("💱", "Валюта баланса"),
    "balances": ("💰", "Балансы"),

})

    # 📡 Технологии
FIELD_MAP.update({
    "band_technology": ("📡", "Технология диапазона"),

})

    # 🏦 Банки
FIELD_MAP.update({

})

    # 🚫 Блокировки
FIELD_MAP.update({
    "banned": ("🚫", "Заблокирован"),

})

    # 🏷️ Штрихкоды
FIELD_MAP.update({
    "barcode": ("🏷️", "Штрихкод"),

})

    # 💵 Базовые суммы
FIELD_MAP.update({
    "base_sum": ("💵", "Базовая сумма"),
})

    # 🔑 Хэши / алгоритмы
FIELD_MAP.update({
    "bcrypt": ("🔑", "bcrypt-хэш"),

})

    # 📅 Даты рождения
FIELD_MAP.update({
    "bdate": ("📅", "Дата рождения"),
    "bday": ("📅", "День рождения"),
    "bday_day": ("📅", "День рождения (день)"),
    "bday_month": ("📅", "День рождения (месяц)"),
    "bday_text": ("📅", "Дата рождения (текст)"),
    "bday_year": ("📅", "Год рождения"),

})

    # 🎁 Льготы / пособия
FIELD_MAP.update({
    "benefit_end_date": ("📅", "Дата окончания льготы"),
    "benefit_name": ("📑", "Название льготы"),
    "benefit_start_date": ("📅", "Дата начала льготы"),

})

    # 🏦 Банковские реквизиты
FIELD_MAP.update({
    "bik": ("🏦", "БИК"),

})

    # 💳 Биллинг
FIELD_MAP.update({
    "billing": ("💳", "Биллинг"),
    "billing_id": ("🆔", "ID биллинга"),

})

    # 💳 Банковские карты
FIELD_MAP.update({
    "bin_code": ("💳", "BIN код"),

})

    # 👤 Биография
FIELD_MAP.update({
    "biography": ("📖", "Биография"),

})

    # 📍 Место рождения
FIELD_MAP.update({
    "birth_area": ("📍", "Область рождения"),
    "birth_certificate": ("📑", "Свидетельство о рождении"),
    "birth_city": ("🏙️", "Город рождения"),
    "birth_country": ("🌍", "Страна рождения"),
    "birth_district": ("🌍", "Район рождения"),
    "birth_place": ("📍", "Место рождения"),
    "birth_punkt": ("📍", "Пункт рождения"),
    "birth_raion": ("🌍", "Район рождения"),
    "birth_region": ("🌍", "Регион рождения"),
    "birth_settlement": ("🏘️", "Поселение рождения"),
    "birthissued_by": ("🏢", "Кем выдано свидетельство о рождении"),
    "birthplace": ("📍", "Место рождения"),

})

    # 💰 Криптовалюты
FIELD_MAP.update({
    "bitcoin": ("₿", "Биткоин"),

})

    # 🚫 Чёрные списки
FIELD_MAP.update({
    "blacklist": ("🚫", "Чёрный список"),
    "blacklisted": ("🚫", "В чёрном списке"),
    "blacklisted_by_me": ("🚫", "Заблокирован мной"),

})

    # ⛔ Блокировки
FIELD_MAP.update({
    "block": ("⛔", "Блокировка"),
    "block_date": ("📅", "Дата блокировки"),

})

    # ✈️ Посадка
FIELD_MAP.update({
    "boarding_point1": ("🛫", "Пункт посадки 1"),
    "boarding_point2": ("🛫", "Пункт посадки 2"),
    "boarding_point3": ("🛫", "Пункт посадки 3"),

})

    # 🛳️ Транспорт
FIELD_MAP.update({
    "boards": ("🛳️", "Борты"),

})

    # 🚗 Авто
FIELD_MAP.update({
    "body": ("🚗", "Кузов"),
    "body_no": ("🚗", "Номер кузова"),
    "body_type": ("🚗", "Тип кузова"),

})

    # 🎁 Бонусы
FIELD_MAP.update({
    "bonus_card": ("💳", "Бонусная карта"),
    "bonus_program": ("🎁", "Бонусная программа"),
    "bonuses_count": ("🎁", "Количество бонусов"),
    "bonuses_granted": ("🎁", "Выданные бонусы"),
    "bonuspay": ("💵", "Бонусная оплата"),

})

    # 📚 Книги
FIELD_MAP.update({
    "book_buyer": ("📚", "Покупатель книг"),
    "book_reader": ("📚", "Читатель книг"),
    "booked_at": ("📅", "Дата бронирования"),
    "bookmark": ("🔖", "Закладка"),
    "books": ("📚", "Книги"),

})

    # 📍 Место рождения (альтернативные поля)
FIELD_MAP.update({
    "born_location": ("📍", "Место рождения"),
    "born_place": ("📍", "Место рождения"),

})

    # 🤖 Боты
FIELD_MAP.update({
    "bot": ("🤖", "Бот"),

})

    # 🏢 Организации
FIELD_MAP.update({
    "brand": ("🏭", "Бренд"),
    "brand_name_licensee": ("🏭", "Название бренда лицензиата"),

})

    # 👩‍🍼 Медицинские данные
FIELD_MAP.update({
    "breast": ("👩‍🍼", "Грудь"),
    "breast_size": ("📏", "Размер груди"),

})

    # 🏢 Организации (продолжение)
FIELD_MAP.update({
    "brnch_branch_id": ("🆔", "ID филиала"),

})

    # 📧 Бухгалтерия
FIELD_MAP.update({
    "buh_email": ("📧", "Email бухгалтера"),
    "buh_fio": ("📛", "ФИО бухгалтера"),
    "buh_phone": ("📞", "Телефон бухгалтера"),

})

    # 🏗️ Здания
FIELD_MAP.update({
    "build": ("🏗️", "Здание"),
    "building": ("🏗️", "Строение"),

})

    # 👔 Бизнес
FIELD_MAP.update({
    "business_profile": ("💼", "Бизнес-профиль"),
    "business_trip": ("🧳", "Командировка"),
    "business_type": ("💼", "Тип бизнеса"),

})

    # 🆔 Идентификаторы
FIELD_MAP.update({
    "buslik_id": ("🆔", "Buslik ID"),
    "bx_user_id": ("🆔", "BX User ID"),

})

    # 📑 Документы
FIELD_MAP.update({
    "by_whom_the_representation_was_issued_doc": ("📑", "Кем выдан документ представительства"),

})

    # 📞 Звонки
FIELD_MAP.update({
    "call_time": ("⏰", "Время звонка"),
    "caller_type": ("📞", "Тип звонящего"),

})

    # 📷 Камеры
FIELD_MAP.update({
    "cams": ("📷", "Камеры"),

})

    # 🔑 Доступы
FIELD_MAP.update({
    "can_access_closed": ("🔑", "Доступ к закрытому"),
    "can_be_invited_group": ("👥", "Можно пригласить в группу"),
    "can_post": ("📝", "Может публиковать"),
    "can_see_all_posts": ("👀", "Может видеть все посты"),
    "can_see_audio": ("🎵", "Может видеть аудио"),
    "can_send_friend_request": ("👥", "Может отправлять запросы в друзья"),
    "can_write_private_message": ("💬", "Может писать личные сообщения"),

})

    # ❌ Отмена
FIELD_MAP.update({
    "cancelation_description": ("💬", "Описание отмены"),

})

    # 📊 Вместимость
FIELD_MAP.update({
    "capacity": ("📊", "Вместимость"),

})

    # 💰 Капитал
FIELD_MAP.update({
    "capital": ("💰", "Капитал"),

})

    # 🚗 Авто (продолжение)
FIELD_MAP.update({
    "car_category": ("🚘", "Категория авто"),
    "car_class": ("🚘", "Класс авто"),

})

    # 🚗 Авто (альтернативные поля)
FIELD_MAP.update({
    "carcass": ("🚗", "Кузов"),
    "carcass_number": ("🚗", "Номер кузова"),

})

    # 💳 Карты
FIELD_MAP.update({
    "card": ("💳", "Карта"),
    "card_added_date": ("📅", "Дата добавления карты"),
    "card_expiration_date": ("📅", "Срок действия карты"),
    "card_expire_date": ("📅", "Дата окончания карты"),
    "card_hash": ("🔑", "Хэш карты"),
    "card_holder": ("👤", "Владелец карты"),
    "card_holder_name": ("👤", "Имя владельца карты"),
    "card_mask": ("💳", "Маска карты"),
    "card_pan": ("💳", "PAN карты"),
})

    # 💳 Карты (продолжение)
FIELD_MAP.update({
    "cards": ("💳", "Карты"),

})

    # 👔 Карьера
FIELD_MAP.update({
    "career": ("💼", "Карьера"),

})

    # 🏳️ Флаги / статусы
FIELD_MAP.update({
    "caretaker_flag": ("🚩", "Флаг опекуна"),

})

    # 🚚 Перевозчики
FIELD_MAP.update({
    "carrier": ("🚚", "Перевозчик"),

})

    # 💵 Наличные
FIELD_MAP.update({
    "cash": ("💵", "Наличные"),
    "cash_to_client": ("💵", "Наличные клиенту"),
    "cashback_balance": ("💰", "Баланс кэшбэка"),

})

    # 👨‍💼 Кассиры
FIELD_MAP.update({
    "cashier": ("👨‍💼", "Кассир"),
    "cashier_id": ("🆔", "ID кассира"),

})

    # 📂 Категории
FIELD_MAP.update({
    "category": ("📂", "Категория"),
    "cats": ("🐱", "Коты / категории"),

})

    # 📑 Сертификаты
FIELD_MAP.update({
    "certificate": ("📑", "Сертификат"),
    "certificate_amount_total": ("💵", "Сумма сертификата"),
    "certificate_amount_type": ("📑", "Тип суммы сертификата"),
    "certificate_number": ("🔢", "Номер сертификата"),
    "certifications": ("📑", "Сертификации"),

})

    # 📅 Изменения
FIELD_MAP.update({
    "change_date": ("📅", "Дата изменения"),
    "changed_fullname_from": ("📛", "ФИО изменено с"),
    "changed_surname_to": ("📛", "Фамилия изменена на"),

})

    # 🎗️ Благотворительность
FIELD_MAP.update({
    "charitable": ("🎗️", "Благотворительность"),

})

    # 🚗 Авто (шасси)
FIELD_MAP.update({
    "chassis": ("🚗", "Шасси"),
    "chassis_no": ("🚗", "Номер шасси"),
    "chassis_number": ("🚗", "Номер шасси"),

})

    # 💬 Чаты
FIELD_MAP.update({
    "chat_name": ("💬", "Название чата"),
    "chat_username": ("👤", "Ник чата"),
    "chats": ("💬", "Чаты"),

})

    # ✅ Проверки
FIELD_MAP.update({
    "checks_left": ("✅", "Оставшиеся проверки"),
    "checkword": ("🔑", "Контрольное слово"),
})

    # 💳 MasterCard
FIELD_MAP.update({
    "mastercard_exist": ("💳", "MasterCard существует"),
    "mastercard_premium_exist": ("💳", "Премиальная MasterCard"),

})

    # ✅ Совпадения
FIELD_MAP.update({
    "matching_name_and_get_method": ("✅", "Совпадение имени и метода получения"),

})

    # ⚖️ Ограничения
FIELD_MAP.update({
    "maximum_permitted_weight": ("⚖️", "Максимальный допустимый вес"),
    "mcl_counter": ("🔢", "Счётчик MCL"),

})

    # 🔑 Хэши
FIELD_MAP.update({
    "md5": ("🔑", "MD5-хэш"),

})

    # 🏥 Медицинское
FIELD_MAP.update({
    "medical_company": ("🏥", "Медицинская компания"),
    "medical_insurance": ("🏥", "Медицинская страховка"),
    "medical_org_bin": ("🏥", "BIN мед. организации"),
    "medicaments": ("💊", "Медикаменты"),
    "medpolis_date": ("📅", "Дата мед. полиса"),
    "medpolis_number": ("🔢", "Номер мед. полиса"),

})

    # 📱 Операторы
FIELD_MAP.update({
    "megafon_score": ("📱", "Счёт Мегафон"),

})

    # 👥 Участники
FIELD_MAP.update({
    "members": ("👥", "Участники"),
    "members_count": ("🔢", "Количество участников"),
    "members_disable_pm": ("🚫", "PM отключены"),
    "members_display_name": ("📛", "Отображаемое имя"),
    "members_l_display_name": ("📛", "Имя (L)"),
    "members_l_username": ("👤", "Логин (L)"),
    "members_profile_views": ("👀", "Просмотры профиля"),

})

    # 🔹 Прочее
FIELD_MAP.update({
    "mera": ("🔹", "Mera"),

})

    # 💬 Сообщения
FIELD_MAP.update({
    "message": ("💬", "Сообщение"),
    "message_count": ("🔢", "Количество сообщений"),
    "msg_total": ("💬", "Всего сообщений"),

})

    # 🚇 Метро
FIELD_MAP.update({
    "metro": ("🚇", "Метро"),
    "metro_station": ("🚇", "Станция метро"),
    "nearest_metro": ("🚇", "Ближайшее метро"),

})

    # 📛 Отчества
FIELD_MAP.update({
    "middle_name": ("📛", "Отчество"),
    "middle_name_lat": ("📛", "Отчество (латиница)"),
    "middle_name_rus": ("📛", "Отчество (рус.)"),

})

    # 🚗 Авто
FIELD_MAP.update({
    "mileage": ("🚗", "Пробег"),

})

    # ⚙️ Mindbox
FIELD_MAP.update({
    "mindbox_updated_at": ("📅", "Дата обновления Mindbox"),

})

    # 💵 Зарплаты
FIELD_MAP.update({
    "minimum_salary": ("💵", "Минимальная зарплата"),
    "monthly_expense": ("💵", "Ежемесячные расходы"),
    "monthly_expense_range": ("💵", "Диапазон расходов"),
    "monthly_income": ("💵", "Ежемесячный доход"),
    "monthly_income_range": ("💵", "Диапазон дохода"),
    "monthly_payment_suspension_reason": ("⚠️", "Причина приостановки платежа"),

})

    # 🌍 География
FIELD_MAP.update({
    "mkad_outside": ("🌍", "За МКАД"),
    "mo": ("🌍", "МО"),

})

    # 📱 Телефоны
FIELD_MAP.update({
    "mobile_phone": ("📱", "Мобильный телефон"),
    "msisdn": ("📱", "MSISDN"),

})

    # 🚗 Авто
FIELD_MAP.update({
    "model": ("🚗", "Модель"),

})

    # ⚖️ Модерация
FIELD_MAP.update({
    "moderation": ("⚖️", "Модерация"),
    "moderationStatus": ("⚖️", "Статус модерации"),

})

    # ⚙️ Изменения
FIELD_MAP.update({
    "modification": ("⚙️", "Модификация"),
    "modified": ("📅", "Изменено"),
    "modified_at": ("📅", "Дата изменения"),
    "modified_by": ("👤", "Кем изменено"),
    "modified_timestamp": ("⏰", "Метка изменения"),
    "modify_date": ("📅", "Дата изменения"),

})

    # 📊 Мониторинг
FIELD_MAP.update({
    "monitorusercount": ("📊", "Количество пользователей (мониторинг)"),

})

    # 🏦 Ипотека
FIELD_MAP.update({
    "mortgage_lender_name": ("🏦", "Ипотечный кредитор"),

})

    # 👩‍👦 Родители
FIELD_MAP.update({
    "mother": ("👩", "Мать"),
    "mother_full_name": ("📛", "ФИО матери"),
    "mother_name": ("📛", "Имя матери"),

})

    # 💡 Мотивация
FIELD_MAP.update({
    "motivation": ("💡", "Мотивация"),

})

    # 🚚 Переезды
FIELD_MAP.update({
    "moved_from": ("📍", "Переехал из"),
    "moved_from_street": ("🚏", "Улица переезда"),
    "movement_details": ("📦", "Детали перемещения"),

})

    # 🎬 Медиа
FIELD_MAP.update({
    "movies": ("🎬", "Фильмы"),
    "music": ("🎵", "Музыка"),

})

    # 📧 Почта
FIELD_MAP.update({
    "msn": ("📧", "MSN"),
    "my_mail": ("📧", "Моя почта"),
    "newsletter_phone": ("📞", "Телефон рассылки"),

})

    # 🏥 Медицинское
FIELD_MAP.update({
    "mult_chest_can": ("🏥", "Множественные грудные данные"),
    "multiple": ("🔢", "Множественные значения"),

})

    # 🏛️ Муниципалитеты
FIELD_MAP.update({
    "municipal_entity": ("🏛️", "Муниципальное образование"),
    "municipality_name": ("🏛️", "Название муниципалитета"),

})

    # 📑 Представительства
FIELD_MAP.update({
    "n_representation": ("📑", "Представительство"),

})

    # 📛 Имена
FIELD_MAP.update({
    "name": ("📛", "Имя"),
    "name_1": ("📛", "Имя 1"),
    "name_document": ("📑", "Имя документа"),
    "name_lat": ("📛", "Имя (латиница)"),
    "names": ("📛", "Имена"),

})

    # 📍 Населённые пункты
FIELD_MAP.update({
    "nas_punkt": ("🏘️", "Населённый пункт"),
    "naspunkt": ("🏘️", "Нас. пункт"),

})

    # 🌍 Национальность
FIELD_MAP.update({
    "nation": ("🌍", "Нация"),

})

    # 💳 НДС
FIELD_MAP.update({
    "nds_number2": ("💳", "НДС номер 2"),

})

    # 🏘️ Районы
FIELD_MAP.update({
    "need_lift": ("🛗", "Нужен лифт"),
    "neighborhood": ("🏘️", "Окрестность"),

})

    # 🌐 Сети
FIELD_MAP.update({
    "network": ("🌐", "Сеть"),

})

    # 🆕 Новое
FIELD_MAP.update({
    "new": ("🆕", "Новое"),
    "new_email": ("📧", "Новый email"),
    "new_foreign_passport": ("🛂", "Новый загранпаспорт"),
    "new_msg": ("💬", "Новое сообщение"),
    "new_pasport_number": ("🛂", "Новый номер паспорта"),
    "new_passport_given_by": ("🏢", "Кем выдан новый паспорт"),
    "new_passport_issued_at": ("📅", "Дата выдачи нового паспорта"),
    "new_passport_issued_region": ("🌍", "Регион выдачи нового паспорта"),
    "new_passport_serie": ("🛂", "Серия нового паспорта"),
    "new_password_hash": ("🔑", "Хэш нового пароля"),
    "new_purse_two_fas": ("👛", "Новый кошелёк (2FA)"),
    "new_uk_info": ("📑", "Новая UK информация"),
    "new_uk_number": ("🔢", "Новый UK номер"),
    "newlogin": ("👤", "Новый логин"),
    "news_num": ("🔢", "Номер новости"),

})

    # 📞 Телефон
FIELD_MAP.update({
    "ngs_id": ("🆔", "NGS ID"),

})

    # 👤 Ники
FIELD_MAP.update({
    "nickName": ("👤", "Ник"),

})

# 🔢 Номера
FIELD_MAP.update({
    "nomer": ("🔢", "Номер"),
    "nomer_pfr": ("🔢", "Номер ПФР"),
})

# 📅 Логины / активность
FIELD_MAP.update({
    "lastlogin": ("📅", "Последний вход"),
    "lastpost": ("📝", "Последний пост"),
    "lastserver": ("💻", "Последний сервер"),
    "lastvisit": ("📅", "Последний визит"),
    "lastvisitDate": ("📅", "Дата последнего визита"),
})

    # 📛 Фамилии
FIELD_MAP.update({
    "lastname_2": ("📛", "Фамилия 2"),

})

    # 🌍 Гео-данные
FIELD_MAP.update({
    "lat": ("🌍", "Широта"),
    "latitude": ("🌍", "Широта"),
    "lon": ("🌍", "Долгота"),
    "lng": ("🌍", "Долгота"),
    "longitude": ("🌍", "Долгота"),

})

    # 📅 Бронирования
FIELD_MAP.update({
    "latesteventbooking": ("📅", "Последнее бронирование события"),
    "latestschedulebooking": ("📅", "Последнее бронирование расписания"),

})

    # ⚖️ Законы
FIELD_MAP.update({
    "law_document": ("📑", "Юридический документ"),
    "law_document_date": ("📅", "Дата документа"),
    "lawyer": ("⚖️", "Юрист"),

})

    # 🛣️ Пути / лиды
FIELD_MAP.update({
    "lead_path": ("🛣️", "Путь лида"),
    "leader1": ("👤", "Лидер 1"),
    "leader2": ("👤", "Лидер 2"),

})

    # 🏆 Лиги
FIELD_MAP.update({
    "league": ("🏆", "Лига"),

})

    # 🌐 Языки
FIELD_MAP.update({
    "learning_language": ("🌐", "Изучаемый язык"),

})

    # 📩 Запросы
FIELD_MAP.update({
    "left_requests": ("📩", "Оставленные запросы"),

})

    # ⚖️ Юридические формы
FIELD_MAP.update({
    "legal_form_code": ("📑", "Код юр. формы"),
    "legal_representative_flag": ("⚖️", "Флаг представителя"),

})

    # 📅 Даты
FIELD_MAP.update({
    "lentaViewDate": ("📅", "Дата просмотра ленты"),

})

    # 📊 Уровни
FIELD_MAP.update({
    "level": ("📊", "Уровень"),

})

    # 📑 Лицензии
FIELD_MAP.update({
    "license": ("📑", "Лицензия"),
    "license_number": ("🔢", "Номер лицензии"),

})

    # 🆔 Идентификаторы
FIELD_MAP.update({
    "lid": ("🆔", "LID"),

})

    # 🌟 Жизненные ценности
FIELD_MAP.update({
    "life_main": ("🌟", "Главное в жизни"),

})

    # 👍 Лайки
FIELD_MAP.update({
    "like_count": ("👍", "Количество лайков"),
    "likes_given": ("👍", "Поставленные лайки"),
    "likes_received": ("👍", "Полученные лайки"),

})

    # ⚖️ Ограничения
FIELD_MAP.update({
    "limit": ("⚖️", "Лимит"),
    "limitations": ("⚖️", "Ограничения"),

})

    # 🔗 Ссылки
FIELD_MAP.update({
    "link": ("🔗", "Ссылка"),
    "linkedin": ("💼", "LinkedIn"),
    "linkedin_id": ("🆔", "LinkedIn ID"),

})

    # 📊 Списки
FIELD_MAP.update({
    "listed_count": ("🔢", "Количество в списке"),

})

    # 🌐 Соцсети
FIELD_MAP.update({
    "livejournal": ("🌐", "LiveJournal"),

})

    # 🏠 Адреса проживания
FIELD_MAP.update({
    "living_address": ("🏠", "Адрес проживания"),
    "living_status": ("📊", "Статус проживания"),

})

    # 💳 Кредиты / займы
FIELD_MAP.update({
    "loan_amount": ("💵", "Сумма займа"),
    "loan_info": ("📑", "Инфо о займе"),
    "loan_status": ("📊", "Статус займа"),
    "loan_type": ("📑", "Тип займа"),

})

    # 🌐 Локализация
FIELD_MAP.update({
    "locale": ("🌐", "Локаль"),
    "locality": ("🏘️", "Населённый пункт"),
    "locality_id": ("🆔", "ID населённого пункта"),

})

    # 📍 Локации
FIELD_MAP.update({
    "locations": ("📍", "Локации"),

})

    # 🔑 Логины
FIELD_MAP.update({
    "logged_ip": ("💻", "IP входа"),
    "login_attempts": ("🔢", "Попытки входа"),
    "login_date": ("📅", "Дата входа"),
    "login_ip": ("💻", "IP входа"),
    "login_time": ("⏰", "Время входа"),
    "loginip": ("💻", "IP логина"),
    "lоgin": ("🔑", "Логин (альтернативное написание)"),

})

    # 🍲 Предпочтения
FIELD_MAP.update({
    "love_spicy": ("🌶️", "Любит острое"),

})

    # 🤝 Лояльность
FIELD_MAP.update({
    "loyal_client": ("🤝", "Лояльный клиент"),
    "loyalty_card": ("💳", "Карта лояльности"),
    "loyalty_card_type": ("💳", "Тип карты лояльности"),
    "loyalty_segment": ("📊", "Сегмент лояльности"),

})

    # 🏥 Медучреждения
FIELD_MAP.update({
    "lpu_code": ("🏥", "Код ЛПУ"),

})

    # 📛 Имена
FIELD_MAP.update({
    "maiden_name": ("📛", "Девичья фамилия"),

})

    # 📧 Почта
FIELD_MAP.update({
    "mail": ("📧", "Почта"),
    "mail_responder": ("📧", "Автоответчик"),
    "mailru_id": ("🆔", "Mail.ru ID"),

})

    # 🏙️ Города
FIELD_MAP.update({
    "main_city": ("🏙️", "Главный город"),

})

    # 🚗 Авто
FIELD_MAP.update({
    "make": ("🚗", "Марка авто"),

})

    # 🏢 Менеджмент
FIELD_MAP.update({
    "management": ("🏢", "Менеджмент"),
    "management_name": ("📛", "Имя менеджмента"),
    "manager": ("👤", "Менеджер"),
    "manager_comment": ("💬", "Комментарий менеджера"),

})

    # 🚗 Производство
FIELD_MAP.update({
    "manufacture_year": ("📅", "Год производства"),

})

    # 📅 Моратории
FIELD_MAP.update({
    "maratorium_date": ("📅", "Дата моратория"),

})

    # 💍 Семейное положение
FIELD_MAP.update({
    "marital": ("💍", "Семейное положение"),
    "marital_status": ("💍", "Статус брака"),
    "marriage": ("💍", "Брак"),
    "marriage_registration_date": ("📅", "Дата регистрации брака"),

})

    # 💳 Карты
FIELD_MAP.update({
    "masked_card": ("💳", "Маскированная карта"),
    "mastercard": ("💳", "MasterCard"),

})

    # ❌ Отмена
FIELD_MAP.update({

})

    # 📊 Вместимость / капитал
FIELD_MAP.update({

})

    # 🚗 Авто
FIELD_MAP.update({

})

    # 💳 Карты
FIELD_MAP.update({
    "cardholderName": ("👤", "Имя владельца карты"),

})

    # ✅ Проверки
FIELD_MAP.update({
    "checkword_time": ("⏰", "Время контрольного слова"),

})

    # 👶 Дети
FIELD_MAP.update({
    "child": ("👶", "Ребёнок"),
    "children": ("👶", "Дети"),
    "childrens_count": ("🔢", "Количество детей"),
    "childs_count": ("🔢", "Количество детей"),

})

    # 📑 Цитаты
FIELD_MAP.update({
    "cited": ("📑", "Цитата"),

})

    # 🌍 Гражданство
FIELD_MAP.update({

})

    # 🏙️ Города
FIELD_MAP.update({
    "city": ("🏙️", "Город"),
    "city_code": ("🔢", "Код города"),
    "city_id": ("🆔", "ID города"),
    "city_name": ("🏙️", "Название города"),

})

    # 📚 Классы
FIELD_MAP.update({
    "class": ("📚", "Класс"),
    "class_code": ("🔢", "Код класса"),
    "class_letter": ("🔤", "Буква класса"),
    "class_number": ("🔢", "Номер класса"),

})

    # 📊 Метрики
FIELD_MAP.update({
    "clicks_count": ("🖱️", "Количество кликов"),

})

    # 👥 Клиенты
FIELD_MAP.update({
    "client": ("👤", "Клиент"),
    "client_comment": ("💬", "Комментарий клиента"),
    "client_discount": ("💵", "Скидка клиента"),
    "client_id": ("🆔", "ID клиента"),
    "client_instagram": ("📱", "Instagram клиента"),
    "client_name": ("📛", "Имя клиента"),
    "client_notes": ("📝", "Заметки клиента"),
    "client_type": ("📑", "Тип клиента"),
    "client_type_id": ("🆔", "ID типа клиента"),
    "clientstatus_ccode": ("📊", "Код статуса клиента"),

})

    # 👕 Одежда
FIELD_MAP.update({
    "clothesSize": ("👕", "Размер одежды"),
    "clothes_size": ("👕", "Размер одежды"),
    "clothing_size": ("👕", "Размер одежды"),

})

    # 👥 Клубы
FIELD_MAP.update({
    "club": ("🎟️", "Клуб"),

})

    # 📊 Кластеры
FIELD_MAP.update({
    "cluster": ("📊", "Кластер"),
    "cluster_level1": ("📊", "Кластер уровень 1"),
    "cluster_level2": ("📊", "Кластер уровень 2"),
    "cluster_level3": ("📊", "Кластер уровень 3"),

})

    # 🔢 Коды
FIELD_MAP.update({
    "code": ("🔢", "Код"),
    "code_issue_date": ("📅", "Дата выдачи кода"),
    "code_or_intercom": ("🔑", "Код / домофон"),
    "code_podr": ("🔢", "Код подразделения"),
    "code_registration_date": ("📅", "Дата регистрации кода"),
    "code_usage_start_date": ("📅", "Дата начала использования кода"),

})

    # 📞 Совместное проживание
FIELD_MAP.update({
    "cohabitant_phone": ("📞", "Телефон сожителя"),

})

    # 📑 Залог
FIELD_MAP.update({
    "collateral_info": ("📑", "Инфо о залоге"),

})

    # 🍽️ Покупки
FIELD_MAP.update({
    "collect_special_foods_buyer": ("🍽️", "Покупатель спец. продуктов"),

})

    # 🎨 Цвета
FIELD_MAP.update({
    "color": ("🎨", "Цвет"),
    "color_group": ("🎨", "Группа цветов"),

})

    # 🔢 Общие номера
FIELD_MAP.update({
    "comm_num": ("🔢", "Номер коммуникации"),

})

    # 💬 Комментарии
FIELD_MAP.update({
    "comment_1c": ("💬", "Комментарий 1С"),
    "comment_client": ("💬", "Комментарий клиента"),
    "comments": ("💬", "Комментарии"),

})

    # 🏢 Должности
FIELD_MAP.update({
    "commercial_вirector": ("💼", "Коммерческий директор"),

})

    # 📊 Общие показатели
FIELD_MAP.update({
    "common_count": ("🔢", "Общее количество"),

})

    # 📡 Связь
FIELD_MAP.update({
    "communication": ("📡", "Коммуникация"),

})

    # 🏢 Компании
FIELD_MAP.update({
    "comp_post": ("💼", "Должность"),
    "comp_specialization": ("💼", "Специализация"),
    "companies": ("🏢", "Компании"),
    "company_info": ("📑", "Инфо о компании"),
    "company_name_internat": ("🏢", "Международное название компании"),
})

    # 🏢 Компании (продолжение)
FIELD_MAP.update({
    "company_scale_code": ("🔢", "Код масштаба компании"),
    "compl": ("📑", "Жалоба / compl"),
    "computer_owner": ("💻", "Владелец компьютера"),

})

    # 📊 Состояния
FIELD_MAP.update({
    "condition": ("📊", "Состояние"),

})

    # ✅ Подтверждения
FIELD_MAP.update({
    "confirm_code": ("🔑", "Код подтверждения"),
    "confirmation_date": ("📅", "Дата подтверждения"),
    "confirmation_sent_at": ("📅", "Дата отправки подтверждения"),
    "confirmed": ("✅", "Подтверждено"),
    "confirmed_at": ("📅", "Дата подтверждения"),

})

    # 📅 Даты
FIELD_MAP.update({
    "connection_date": ("📅", "Дата подключения"),

})

    # 💵 Консалтинг
FIELD_MAP.update({
    "consulting_cost": ("💵", "Стоимость консалтинга"),

})

    # 👥 Контакты
FIELD_MAP.update({
    "contact": ("👤", "Контакт"),
    "contact_fio": ("📛", "ФИО контакта"),
    "contact_id": ("🆔", "ID контакта"),
    "contact_info": ("📑", "Инфо о контакте"),
    "contact_person_alt": ("👤", "Альтернативное контактное лицо"),
    "contact_post": ("💼", "Должность контакта"),
    "contacts": ("👥", "Контакты"),
    "contactsCount": ("🔢", "Количество контактов"),

})

    # 📑 Документы
FIELD_MAP.update({
    "content_of_ID": ("📑", "Содержание ID"),
    "contract": ("📑", "Контракт"),
    "contract_num": ("🔢", "Номер контракта"),
    "contract_number": ("🔢", "Номер контракта"),

})

    # 🌐 Соцсети
FIELD_MAP.update({
    "converge_soc": ("🌐", "Соц. конвергенция"),

})

    # 🍳 Хобби
FIELD_MAP.update({
    "cooking_enthusiast": ("🍳", "Любитель готовки"),

})

    # 🌍 Координаты
FIELD_MAP.update({
    "coordinates": ("🌍", "Координаты"),
    "coords": ("🌍", "Координаты"),

})

    # 🏢 Здания
FIELD_MAP.update({
    "corpus": ("🏢", "Корпус"),

})

    # 📅 Даты
FIELD_MAP.update({
    "correction_date": ("📅", "Дата исправления"),

})

    # 🏦 Банки
FIELD_MAP.update({
    "correspondent_account": ("🏦", "Корреспондентский счёт"),

})

    # 💵 Стоимость
FIELD_MAP.update({
    "cost": ("💵", "Стоимость"),

})

    # 📊 Счётчики
FIELD_MAP.update({
    "count_comment": ("🔢", "Количество комментариев"),
    "count_persons": ("🔢", "Количество персон"),
    "counterparty_phone": ("📞", "Телефон контрагента"),
    "counters.comments": ("💬", "Счётчик комментариев"),
    "counters.hits": ("👀", "Счётчик просмотров"),
    "counters.likes": ("👍", "Счётчик лайков"),

})

    # 🌍 Страны
FIELD_MAP.update({
    "countries": ("🌍", "Страны"),
    "country": ("🌍", "Страна"),
    "countryIso": ("🌍", "ISO страны"),
    "country_code": ("🔢", "Код страны"),
    "country_iso": ("🌍", "ISO страны"),
    "country_name": ("🌍", "Название страны"),
    "country_of_birth": ("🌍", "Страна рождения"),
    "country_of_study": ("🎓", "Страна обучения"),

})

    # 🏘️ Районы
FIELD_MAP.update({
    "county": ("🏘️", "Округ"),
    "county_name": ("🏘️", "Название округа"),

})

    # 🎟️ Купоны
FIELD_MAP.update({
    "coupon": ("🎟️", "Купон"),

})

    # 🚚 Курьеры
FIELD_MAP.update({
    "courier_comment": ("💬", "Комментарий курьера"),
    "courier_id": ("🆔", "ID курьера"),

})

    # 🎓 Курсы
FIELD_MAP.update({
    "course": ("🎓", "Курс"),
    "course_number": ("🔢", "Номер курса"),
    "courses": ("🎓", "Курсы"),

})

    # ⚖️ Суд
FIELD_MAP.update({
    "court": ("⚖️", "Суд"),
    "court_date": ("📅", "Дата суда"),

})

    # 🦠 Covid
FIELD_MAP.update({
    "covid_vaccinated": ("💉", "Вакцинирован от COVID"),

})

    # 📅 Создание
FIELD_MAP.update({
    "created": ("📅", "Создано"),
    "createdAt": ("📅", "Создано (At)"),
    "createdDateTime": ("📅", "Дата и время создания"),
    "created_by_id": ("🆔", "Создано пользователем"),
    "created_date": ("📅", "Дата создания"),
    "created_on": ("📅", "Дата создания"),
    "creation_date": ("📅", "Дата создания"),
    "creation_time": ("⏰", "Время создания"),

})

    # 💳 Кредиты
FIELD_MAP.update({
    "credit_account_remains": ("💳", "Остаток по кредитному счёту"),
    "credit_card_exist": ("💳", "Кредитная карта существует"),
    "credit_last_amount": ("💵", "Последняя сумма кредита"),
    "credit_max_amount": ("💵", "Максимальная сумма кредита"),
    "credit_rating": ("📊", "Кредитный рейтинг"),

})

    # ⚖️ Преступления
FIELD_MAP.update({
    "crime_init_date": ("📅", "Дата начала дела"),
    "crime_type": ("⚖️", "Тип преступления"),
    "criminal_record": ("⚖️", "Судимость"),

})

    # 📊 Критичность
FIELD_MAP.update({
    "criticality_level": ("📊", "Уровень критичности"),

})

    # 🖼️ Фото
FIELD_MAP.update({
    "crop_photo": ("🖼️", "Обрезанное фото"),

})

    # 📅 Даты
FIELD_MAP.update({
    "crossing_date": ("📅", "Дата пересечения"),

})

    # 💱 Валюта
FIELD_MAP.update({
    "currency_code": ("💱", "Код валюты"),

})

    # 💻 Текущие сессии
FIELD_MAP.update({
    "current_ip": ("💻", "Текущий IP"),
    "current_sign_in_at": ("📅", "Дата текущего входа"),
    "current_sign_in_ip": ("💻", "IP текущего входа"),

})

    # ⚙️ Кастомные поля
FIELD_MAP.update({
    "customFields": ("⚙️", "Пользовательские поля"),
    "custom_title": ("📛", "Пользовательский заголовок"),
    "custombonusper": ("💵", "Бонус (custom)"),

})

    # 👥 Клиенты
FIELD_MAP.update({
    "customer": ("👤", "Клиент"),
    "customer_id": ("🆔", "ID клиента"),
    "customer_message": ("💬", "Сообщение клиента"),

})

    # 📅 Даты обработки
FIELD_MAP.update({
    "dat_process": ("📅", "Дата обработки"),
    "dat_recognize": ("📅", "Дата распознавания"),

})

    # 📊 Данные
FIELD_MAP.update({
    "data": ("📊", "Данные"),
    "data_anonymized": ("📊", "Анонимизированные данные"),
    "datacenter": ("💻", "Датацентр"),
    "dataprekrashch": ("📅", "Дата прекращения"),
    "datazapisi": ("📅", "Дата записи"),

})

    # 📅 Даты
FIELD_MAP.update({
    "date": ("📅", "Дата"),
    "dateCreated": ("📅", "Дата создания"),
    "dateExpire": ("📅", "Дата окончания"),
    "dateIssue": ("📅", "Дата выдачи"),
    "date_added": ("📅", "Дата добавления"),
    "date_cancelled": ("📅", "Дата отмены"),
    "date_create": ("📅", "Дата создания"),
    "date_created": ("📅", "Дата создания"),
    "date_delivered": ("📅", "Дата доставки"),
    "date_document": ("📅", "Дата документа"),
    "date_end": ("📅", "Дата окончания"),
    "date_future_delivery": ("📅", "Дата будущей доставки"),
    "date_inc": ("📅", "Дата инцидента"),
    "date_lastact": ("📅", "Дата последнего действия"),
    "date_log_last": ("📅", "Дата последнего лога"),
})

    # 📅 Даты (продолжение)
FIELD_MAP.update({
    "date_modified": ("📅", "Дата изменения"),
    "date_modify": ("📅", "Дата модификации"),
    "date_of_birth_of_trustee": ("📅", "Дата рождения доверенного лица"),
    "date_of_first_registration": ("📅", "Дата первой регистрации"),
    "date_of_issue": ("📅", "Дата выдачи"),
    "date_of_issue_of_the_insurance_policy": ("📅", "Дата выдачи страхового полиса"),
    "date_of_operation": ("📅", "Дата операции"),
    "date_of_registration": ("📅", "Дата регистрации"),
    "date_of_registration_certificate": ("📅", "Дата свидетельства о регистрации"),
    "date_of_representation": ("📅", "Дата представительства"),
    "date_order": ("📅", "Дата заказа"),
    "date_prev_PTS": ("📅", "Дата предыдущего ПТС"),
    "date_reg": ("📅", "Дата регистрации"),
    "date_register": ("📅", "Дата регистрации"),
    "date_registered": ("📅", "Дата регистрации"),
    "date_registration_of_a_legal_entity": ("📅", "Дата регистрации юр. лица"),
    "date_rejected": ("📅", "Дата отклонения"),
    "date_start": ("📅", "Дата начала"),
    "date_termination": ("📅", "Дата завершения"),
    "date_time": ("⏰", "Дата и время"),
    "date_validity_card": ("📅", "Срок действия карты"),

})

    # 📅 Даты (варианты)
FIELD_MAP.update({
    "dates": ("📅", "Даты"),
    "datetime_delivered": ("📅", "Дата/время доставки"),
    "datetime_future_delivery": ("📅", "Дата/время будущей доставки"),

})

    # 📅 Проживание
FIELD_MAP.update({
    "days_stay": ("📅", "Дни пребывания"),

})

    # ⚠️ Деактивация
FIELD_MAP.update({
    "deactivated": ("🚫", "Деактивировано"),

})

    # ⚰️ Смерть
FIELD_MAP.update({
    "death": ("⚰️", "Смерть"),
    "death_certificate": ("📑", "Свидетельство о смерти"),
    "death_certificate_recipient": ("👤", "Получатель свидетельства о смерти"),
    "death_date": ("📅", "Дата смерти"),
    "death_place": ("📍", "Место смерти"),
    "death_reason": ("⚰️", "Причина смерти"),
    "death_record_date": ("📅", "Дата записи о смерти"),
    "death_record_number": ("🔢", "Номер записи о смерти"),

})

    # 💳 Дебет
FIELD_MAP.update({
    "debit_account_remains": ("💳", "Остаток по дебетовому счёту"),

})

    # 💰 Долги
FIELD_MAP.update({
    "debt_amount": ("💰", "Сумма долга"),
    "debtor": ("👤", "Должник"),

})

    # ⚖️ Решения
FIELD_MAP.update({
    "decision_date": ("📅", "Дата решения"),
    "decline_reason": ("⚠️", "Причина отказа"),
    "decree": ("📑", "Указ"),

})

    # 👤 Профили
FIELD_MAP.update({
    "default_profile_image": ("🖼️", "Изображение профиля по умолчанию"),
    "default_value": ("🔹", "Значение по умолчанию"),

})

    # 🗑️ Удаления
FIELD_MAP.update({
    "deleted": ("🗑️", "Удалено"),
    "deleted_at": ("📅", "Дата удаления"),
    "deletedat": ("📅", "Дата удаления"),

})

    # 📦 Доставка
FIELD_MAP.update({
    "delivered_at": ("📅", "Дата доставки"),
    "delivery": ("🚚", "Доставка"),
    "delivery_address": ("🏠", "Адрес доставки"),
    "delivery_city": ("🏙️", "Город доставки"),
    "delivery_city_id": ("🆔", "ID города доставки"),
    "delivery_coutry": ("🌍", "Страна доставки"),
    "delivery_date": ("📅", "Дата доставки"),
    "delivery_info": ("📑", "Инфо о доставке"),
    "delivery_method": ("🚚", "Метод доставки"),
    "delivery_price": ("💵", "Стоимость доставки"),
    "delivery_type": ("📦", "Тип доставки"),

})

    # 🏢 Отделы
FIELD_MAP.update({
    "department_head_full_name": ("📛", "ФИО руководителя отдела"),
    "departmentcode": ("🔢", "Код отдела"),

})

    # ✈️ Отправления
FIELD_MAP.update({
    "departure": ("🛫", "Отправление"),
    "departure_airport": ("🛫", "Аэропорт отправления"),
    "departure_place": ("📍", "Место отправления"),
    "departure_point": ("📍", "Пункт отправления"),
    "departure_station": ("🚉", "Станция отправления"),
    "departure_time": ("⏰", "Время отправления"),

})

    # 👨‍👩‍👧‍👦 Семья
FIELD_MAP.update({
    "dependants": ("👨‍👩‍👧‍👦", "Иждивенцы"),
    "dependants_count": ("🔢", "Количество иждивенцев"),

})

    # 💵 Депозиты
FIELD_MAP.update({
    "depositAmount": ("💵", "Сумма депозита"),
    "deposits_calc_time": ("⏰", "Время расчёта депозитов"),

})

    # 👤 Должностные лица
FIELD_MAP.update({
    "deputy": ("👤", "Заместитель"),

})

    # 📄 Описание
FIELD_MAP.update({
    "description": ("📄", "Описание"),
    "designation": ("🏷️", "Обозначение"),

})

    # 💼 Работа
FIELD_MAP.update({
    "desired_work_schedule": ("📅", "Желаемый график работы"),

})

    # ✈️ Пункты назначения
FIELD_MAP.update({
    "destination": ("📍", "Пункт назначения"),
    "destination_airport": ("🛬", "Аэропорт назначения"),
})

    # 📅 Даты (продолжение)
FIELD_MAP.update({

})

    # 📅 Даты (варианты)
FIELD_MAP.update({

})

    # 📅 Проживание
FIELD_MAP.update({

})

    # ⚠️ Деактивация
FIELD_MAP.update({

})

    # ⚰️ Смерть
FIELD_MAP.update({

})

    # 💳 Дебет
FIELD_MAP.update({

})

    # 💰 Долги
FIELD_MAP.update({

})

    # ⚖️ Решения
FIELD_MAP.update({

})

    # 👤 Профили
FIELD_MAP.update({

})

    # 🗑️ Удаления
FIELD_MAP.update({

})

    # 📦 Доставка
FIELD_MAP.update({

})

    # 🏢 Отделы
FIELD_MAP.update({

})

    # ✈️ Отправления
FIELD_MAP.update({

})

    # 👨‍👩‍👧‍👦 Семья
FIELD_MAP.update({

})

    # 💵 Депозиты
FIELD_MAP.update({

})

    # 👤 Должностные лица
FIELD_MAP.update({

})

    # 📄 Описание
FIELD_MAP.update({

})

    # 💼 Работа
FIELD_MAP.update({

})

    # ✈️ Пункты назначения
FIELD_MAP.update({

})

    # 📑 Детали
FIELD_MAP.update({
    "details": ("📑", "Детали"),

})

    # 💻 Устройства
FIELD_MAP.update({
    "device": ("💻", "Устройство"),
    "device_id": ("🆔", "ID устройства"),
    "device_model": ("💻", "Модель устройства"),
    "device_type": ("💻", "Тип устройства"),

})

    # 🏥 Диагнозы
FIELD_MAP.update({
    "diagnosis_1": ("🏥", "Диагноз 1"),
    "diagnosis_2": ("🏥", "Диагноз 2"),

})

    # 💎 Алмазы
FIELD_MAP.update({
    "diamonds": ("💎", "Алмазы"),

})

    # 🔹 Прочее
FIELD_MAP.update({
    "digitalf22activate": ("🔹", "Digital F22 активация"),

})

    # ↔️ Направления
FIELD_MAP.update({
    "direction": ("↔️", "Направление"),

})

    # 👔 Руководители
FIELD_MAP.update({
    "director": ("👔", "Директор"),
    "director_name": ("📛", "Имя директора"),

})

    # ♿ Инвалидность
FIELD_MAP.update({
    "disability_group": ("♿", "Группа инвалидности"),
    "disabled_at": ("📅", "Дата инвалидности"),

})

    # 🎮 Discord
FIELD_MAP.update({
    "discord_id": ("🆔", "Discord ID"),
    "discord_name": ("👤", "Discord имя"),

})

    # 💳 Скидки
FIELD_MAP.update({
    "discount_card_verified": ("💳", "Скидочная карта подтверждена"),

})

    # 👎 Дизлайки
FIELD_MAP.update({
    "dislikes_given": ("👎", "Поставленные дизлайки"),
    "dislikes_received": ("👎", "Полученные дизлайки"),

})

    # 🚚 Доставка
FIELD_MAP.update({
    "dispatch": ("🚚", "Отправка"),

})

    # 👤 Отображение
FIELD_MAP.update({
    "display_name": ("📛", "Отображаемое имя"),
    "display_style_group_id": ("🆔", "ID стиля отображения"),

})

    # 📍 Дистанция
FIELD_MAP.update({
    "distance_branch_client": ("📏", "Дистанция до филиала"),

})

    # 🏘️ Районы
FIELD_MAP.update({
    "district": ("🏘️", "Район"),

})

    # 🏢 Подразделения
FIELD_MAP.update({
    "division": ("🏢", "Подразделение"),

})

    # 🛠️ Хобби
FIELD_MAP.update({
    "do_it_yourselfers": ("🛠️", "Любители DIY"),

})

    # 📅 Даты рождения
FIELD_MAP.update({
    "dob": ("📅", "Дата рождения"),

})

    # 📑 Документы
FIELD_MAP.update({
    "docCountry": ("🌍", "Страна документа"),
    "doc_at": ("📅", "Дата документа"),
    "doc_end": ("📅", "Дата окончания документа"),
})

    # 📑 Документы (продолжение)
FIELD_MAP.update({
    "doc_number": ("🔢", "Номер документа"),
    "doc_series": ("🔢", "Серия документа"),
    "doc_type_code": ("🔢", "Код типа документа"),
    "docnomer": ("🔢", "Номер документа"),
    "docnumber": ("🔢", "Номер документа"),
    "docseria": ("🔢", "Серия документа"),
    "docserie": ("🔢", "Серия документа"),

})

    # 👨‍⚕️ Медицинское
FIELD_MAP.update({
    "doctor": ("👨‍⚕️", "Доктор"),

})

    # 📑 Документы (варианты)
FIELD_MAP.update({
    "document": ("📑", "Документ"),
    "document_2": ("📑", "Документ 2"),
    "document_data": ("📑", "Данные документа"),
    "document_date": ("📅", "Дата документа"),
    "document_expire_date": ("📅", "Дата окончания документа"),
    "document_expiry_date": ("📅", "Дата окончания документа"),
    "document_full": ("📑", "Полный документ"),
    "document_given_by": ("🏢", "Кем выдан документ"),
    "document_given_date": ("📅", "Дата выдачи документа"),
    "document_id_passport": ("🆔", "ID паспорта"),
    "document_issue_date": ("📅", "Дата выдачи документа"),
    "document_issued_by": ("🏢", "Кем выдан документ"),
    "document_name": ("📑", "Название документа"),
    "document_number": ("🔢", "Номер документа"),
    "document_reference": ("📑", "Ссылка на документ"),
    "document_serie": ("🔢", "Серия документа"),
    "document_series": ("🔢", "Серия документа"),
    "document_series_number": ("🔢", "Номер серии документа"),
    "document_type": ("📑", "Тип документа"),
    "documents": ("📑", "Документы"),
    "documentseries": ("🔢", "Серия документа"),
    "documet_number": ("🔢", "Номер документа (опечатка)"),

})

    # 🐶 Животные
FIELD_MAP.update({
    "dogs": ("🐶", "Собаки"),

})

    # 🛠️ Действия
FIELD_MAP.update({
    "doit": ("🛠️", "Сделать"),

})

    # 🌐 Домены
FIELD_MAP.update({
    "domain": ("🌐", "Домен"),

})

    # 🔑 Домофоны
FIELD_MAP.update({
    "domofon": ("🔑", "Домофон"),
    "domophone": ("🔑", "Домофон"),

})

    # 📵 Звонки
FIELD_MAP.update({
    "dont_call": ("📵", "Не звонить"),

})

    # 🚪 Двери
FIELD_MAP.update({
    "doorway": ("🚪", "Подъезд"),
    "dormitory_number": ("🏢", "Номер общежития"),

})

    # 📑 Доверенности
FIELD_MAP.update({
    "doverennost": ("📑", "Доверенность"),

})

    # 🏢 Организации
FIELD_MAP.update({
    "dpi_organization": ("🏢", "Организация DPI"),
    "drfo": ("🆔", "DRFO"),

})

    # 🚗 Авто
FIELD_MAP.update({
    "drive_unit": ("🚗", "Привод"),
    "driver_category": ("🚗", "Категория водителя"),
    "driver_id": ("🆔", "ID водителя"),
    "driver_licence": ("🛂", "Водительское удостоверение"),
    "driver_license": ("🛂", "Водительское удостоверение"),
    "drivers": ("🚗", "Водители"),

})

    # 💳 Скидки
FIELD_MAP.update({
    "dscnt_discount_id": ("🆔", "ID скидки"),

})

    # ⏱️ Продолжительность
FIELD_MAP.update({
    "duration": ("⏱️", "Продолжительность"),

})

    # 🏢 Организации
FIELD_MAP.update({
    "edrp": ("🆔", "ЕДРПОУ"),

})

    # 🎓 Образование
FIELD_MAP.update({
    "education": ("🎓", "Образование"),
    "education_document": ("📑", "Документ об образовании"),
    "education_faculty": ("🎓", "Факультет"),
    "education_form": ("🎓", "Форма обучения"),
    "education_institution": ("🎓", "Учебное заведение"),
    "education_level": ("🎓", "Уровень образования"),
    "education_profession": ("🎓", "Профессия"),
    "education_status": ("🎓", "Статус образования"),
    "educations": ("🎓", "Образования"),

})

    # ⚖️ Соц. выплаты
FIELD_MAP.update({
    "edv_case_number": ("🔢", "Номер дела ЕДВ"),
    "edv_registry_date": ("📅", "Дата регистрации ЕДВ"),
    "edv_right_records_count": ("🔢", "Количество записей ЕДВ"),
    "edv_total": ("💵", "Сумма ЕДВ"),

})

    # 🆔 Идентификаторы
FIELD_MAP.update({
    "ein": ("🆔", "EIN"),

})

    # 🗳️ Выборы
FIELD_MAP.update({
    "election_date": ("📅", "Дата выборов"),
    "election_name": ("🗳️", "Название выборов"),

})

    # 📧 Почта
FIELD_MAP.update({
    "email2": ("📧", "Email 2"),
    "email_2": ("📧", "Email 2"),
    "email_old": ("📧", "Старый email"),
    "emails": ("📧", "Emails"),
    "employee_mail": ("📧", "Email сотрудника"),

})

    # 👔 Работодатели
FIELD_MAP.update({
    "employer_name": ("🏢", "Работодатель"),

})

    # 💼 Занятость
FIELD_MAP.update({
    "employment": ("💼", "Занятость"),
    "employment_type": ("💼", "Тип занятости"),

})

    # 📅 Даты
FIELD_MAP.update({
    "end_date": ("📅", "Дата окончания"),
    "end_living_date": ("📅", "Дата окончания проживания"),
    "ending_date": ("📅", "Дата окончания"),

})

    # ⚖️ Исполнение
FIELD_MAP.update({
    "enforcement_date": ("📅", "Дата исполнения"),
    "enforcement_proceedings": ("⚖️", "Исполнительное производство"),

})

    # 📊 Вовлечённость
FIELD_MAP.update({
    "engagement_explain": ("💬", "Объяснение вовлечённости"),
    "engagement_explain_last_month": ("💬", "Объяснение вовлечённости (прошлый месяц)"),
    "engagement_score": ("📊", "Оценка вовлечённости"),
    "engagement_score_last_month": ("📊", "Оценка вовлечённости (прошлый месяц)"),

})

    # 🚗 Двигатели
FIELD_MAP.update({
    "engine": ("🚗", "Двигатель"),
    "engine_model": ("🚗", "Модель двигателя"),
    "engine_no": ("🔢", "Номер двигателя"),
    "engine_number": ("🔢", "Номер двигателя"),
    "engine_power_kw": ("⚡", "Мощность двигателя (кВт)"),
    "engine_power_l_s": ("⚡", "Мощность двигателя (л.с.)"),
    "engine_size": ("📏", "Объём двигателя"),
    "engine_type": ("⚙️", "Тип двигателя"),

})

    # 🌐 Языки
FIELD_MAP.update({
    "english_language_level": ("🌐", "Уровень английского языка"),

})

    # 🏥 Медицинское
FIELD_MAP.update({
    "enp": ("🆔", "ЕНП"),

})

    # 🏢 Организации
FIELD_MAP.update({
    "enterprise_checkpoint": ("🏢", "Контрольная точка предприятия"),
    "enterprise_codeiyatiya": ("🆔", "Код предприятия"),
    "enterprise_ogrn": ("🏢", "ОГРН предприятия"),
    "enterprise_tin": ("🏢", "ИНН предприятия"),

})

    # 📑 Реестры
FIELD_MAP.update({
    "entity_registry_type": ("📑", "Тип реестра"),

})

    # 🚪 Вход
FIELD_MAP.update({
    "entrance": ("🚪", "Подъезд / вход"),
})

    # 🌍 Окружение / среда
FIELD_MAP.update({
    "environment": ("🌍", "Окружение / среда"),

})

    # ⚠️ Ошибки
FIELD_MAP.update({
    "error": ("⚠️", "Ошибка"),
    "error_code": ("⚠️", "Код ошибки"),
    "error_description": ("⚠️", "Описание ошибки"),
    "error_message": ("⚠️", "Сообщение об ошибке"),
    "error_text": ("⚠️", "Текст ошибки"),

})

    # 📧 Электронная почта (варианты)
FIELD_MAP.update({
    "es_mail": ("📧", "Email (ES)"),
    "esender": ("📧", "Отправитель (ES)"),

})

    # 📊 Оценки / баллы
FIELD_MAP.update({
    "estimation": ("📊", "Оценка"),
    "estimate": ("📊", "Смета / оценка"),
    "estimated_delivery_date": ("📅", "Ожидаемая дата доставки"),

})

    # 📅 События
FIELD_MAP.update({
    "event": ("🎉", "Событие"),
    "event_date": ("📅", "Дата события"),
    "event_id": ("🆔", "ID события"),
    "event_name": ("📛", "Название события"),
    "event_type": ("📑", "Тип события"),

})

    # 📦 Примеры
FIELD_MAP.update({
    "example": ("📑", "Пример"),
    "examples": ("📑", "Примеры"),

})

    # 📊 Обмен
FIELD_MAP.update({
    "exchange_rate": ("💱", "Курс обмена"),
    "exchange_currency": ("💱", "Валюта обмена"),

})

    # 📑 Исполнение
FIELD_MAP.update({
    "execution_date": ("📅", "Дата исполнения"),
    "execution_time": ("⏰", "Время исполнения"),

})

    # 📊 Упражнения
FIELD_MAP.update({
    "exercise": ("🏋️", "Упражнение"),
    "exercise_type": ("🏋️", "Тип упражнения"),

})

    # 📦 Экспорт
FIELD_MAP.update({
    "export_date": ("📅", "Дата экспорта"),
    "export_id": ("🆔", "ID экспорта"),
    "export_status": ("📊", "Статус экспорта"),

})

    # 👁️ Видимость
FIELD_MAP.update({
    "exposure": ("👁️", "Экспозиция"),
    "exposure_time": ("⏰", "Время экспозиции"),

})

    # 📑 Расходы
FIELD_MAP.update({
    "expense": ("💵", "Расход"),
    "expenses": ("💵", "Расходы"),
    "expenses_monthly": ("💵", "Ежемесячные расходы"),

})

    # 📊 Опыт
FIELD_MAP.update({
    "experience": ("⭐", "Опыт"),
    "experience_level": ("⭐", "Уровень опыта"),

})

    # 📑 Эксперименты
FIELD_MAP.update({
    "experiment": ("🔬", "Эксперимент"),
    "experiment_id": ("🆔", "ID эксперимента"),

})

    # 📦 Экспорт / импорт
FIELD_MAP.update({
    "exporter": ("🚚", "Экспортёр"),
    "importer": ("🚚", "Импортёр"),

})

    # 📊 Экспозиции
FIELD_MAP.update({
    "exposition": ("🖼️", "Экспозиция"),
    "exposition_date": ("📅", "Дата экспозиции"),

})

    # 📑 Расширения
FIELD_MAP.update({
    "extension": ("📑", "Расширение"),
    "extension_date": ("📅", "Дата продления"),
    "extension_number": ("🔢", "Номер расширения"),

})

    # 📊 Внешние данные
FIELD_MAP.update({
    "external_id": ("🆔", "Внешний ID"),
    "external_link": ("🔗", "Внешняя ссылка"),
    "external_source": ("🌐", "Внешний источник"),

})

    # 📑 Экстра
FIELD_MAP.update({
    "extra": ("➕", "Дополнительно"),
    "extra_info": ("📑", "Дополнительная информация"),
    "extra_notes": ("📝", "Дополнительные заметки"),
})

# 💳 Финансы / Ошибки / Документы / Персональные данные / Адреса / Соцсети / Технические
FIELD_MAP.update({
    "Amount": ("💰", "Сумма"),
    "ErrorCode": ("❌", "Код ошибки"),
    "ErrorMessage": ("💬", "Сообщение об ошибке"),
    "Firstname": ("📛", "Имя"),
    "HP_power": ("⚡", "Мощность (л.с.)"),
    "IIN": ("🆔", "ИИН"),
    "LastOpenDate": ("📅", "Дата последнего открытия"),
    "LastSessionDay": ("📅", "Последний день сессии"),
    "Location": ("📍", "Локация"),
    "OrderStatus": ("📦", "Статус заказа"),
    "PTS": ("🚘", "ПТС"),
    "PTS_date": ("📅", "Дата ПТС"),
    "Pan": ("💳", "PAN"),
    "PlatformFamilyReg": ("🖥️", "Регистрация платформы"),
    "RegistrationDate": ("📅", "Дата регистрации"),
    "SVehicle": ("🚗", "Транспортное средство"),
    "VIN": ("🚗", "VIN"),
    "actual_place_type": ("🏠", "Тип фактического места"),
    "actual_provinces": ("🗺️", "Фактические регионы"),
    "ad_url": ("🔗", "Ссылка на объявление"),
    "added_income": ("💵", "Дополнительный доход"),
    "addition": ("➕", "Дополнение"),
    "addition1": ("➕", "Дополнение 1"),
    "addition2": ("➕", "Дополнение 2"),
    "addition_info": ("📝", "Информация дополнительно"),
    "addition_social_contact": ("👥", "Социальный контакт"),
    "additional": ("➕", "Дополнительно"),
    "additional_contact": ("📞", "Доп. контакт"),
    "additional_contacts": ("📞", "Доп. контакты"),
    "additional_data_added_date": ("📅", "Дата добавления данных"),
    "additional_educations": ("🎓", "Доп. образование"),
    "additional_info": ("📝", "Доп. информация"),
    "additional_information": ("📝", "Дополнительная информация"),
    "additional_phones": ("📱", "Доп. телефоны"),
    "additional_privileges": ("🎖️", "Доп. привилегии"),
    "additionally": ("➕", "Дополнительно"),
    "additions": ("➕", "Дополнения"),
    "addr_kv": ("🏠", "Квартира"),
    "addr_other": ("🏠", "Другой адрес"),
    "address_title": ("🏠", "Название адреса"),
    "assumed_position": ("💼", "Предполагаемая должность"),
    "base_type": ("📄", "Базовый тип"),
    "company_name_native": ("🏢", "Название компании (ориг.)"),
    "doc_end_fact": ("📄", "Дата окончания документа"),
    "entry": ("➡️", "Запись"),
    "epr_like_given": ("👍", "Поставленные лайки"),
    "err_msg": ("⚠️", "Сообщение об ошибке"),
    "esia_id": ("🆔", "ЕСИА ID"),
    "esiaid": ("🆔", "ЕСИА ID"),
    "ethnic_code": ("🌐", "Этнический код"),
    "ethnic_group": ("🌐", "Этническая группа"),
    "events": ("📅", "События"),
    "exchange": ("💱", "Обмен"),
    "executor": ("👤", "Исполнитель"),
    "exercise_enthusiast": ("🏃", "Любитель спорта"),
    "exp_date": ("📅", "Дата окончания"),
    "experience_company": ("🏢", "Компания (опыт)"),
    "experience_position": ("💼", "Должность (опыт)"),
    "experience_profession": ("🛠️", "Профессия (опыт)"),
    "experience_years": ("📆", "Стаж (годы)"),
    "experiences": ("📚", "Опыт"),
    "expert": ("🎓", "Эксперт"),
    "expiration": ("📅", "Срок действия"),
    "expire_month": ("📅", "Месяц окончания"),
    "expire_year": ("📅", "Год окончания"),
    "express_card_exist": ("💳", "Наличие экспресс-карты"),
    "external_auth_id": ("🆔", "Внешний ID авторизации"),
    "f_house_id": ("🏠", "ID дома"),
    "f_office": ("🏢", "Офис"),
    "facebook": ("📘", "Facebook"),
    "facebook_email": ("📧", "Email Facebook"),
    "facebook_id": ("🆔", "Facebook ID"),
    "facebook_imgUrl": ("🖼️", "Фото Facebook"),
    "facebook_name": ("📛", "Имя Facebook"),
    "facebook_nickName": ("📛", "Ник Facebook"),
    "fact_address": ("🏠", "Фактический адрес"),
    "fact_postal_index": ("🏤", "Фактический индекс"),
    "faculty": ("🎓", "Факультет"),
    "faculty_name": ("🎓", "Название факультета"),
    "failed_logins": ("🔒", "Неудачные входы"),
    "fakt_address": ("🏠", "Адрес (вариант)"),
    "family": ("👨‍👩‍👧‍👦", "Семья"),
    "family_income": ("💵", "Доход семьи"),
    "family_size": ("👨‍👩‍👧‍👦", "Размер семьи"),
    "family_status": ("💍", "Семейное положение"),
    "fast_chest": ("🎁", "Быстрый сундук"),
    "father": ("👨", "Отец"),
    "father_full_name": ("📛", "ФИО отца"),
    "father_name": ("📛", "Имя отца"),
    "favorite_category": ("⭐", "Любимая категория"),
    "favorite_day": ("📅", "Любимый день"),
    "favorite_dish": ("🍽️", "Любимое блюдо"),
    "favorite_time": ("⏰", "Любимое время"),
    "favorites": ("⭐", "Избранное"),
    "favourites_count": ("🔢", "Количество избранного"),
    "fax": ("📠", "Факс"),
    "fb_birth_date": ("📅", "Дата рождения (FB)"),
    "fb_gender": ("⚧", "Пол (FB)"),
    "fb_id": ("🆔", "Facebook ID"),
    "fb_name": ("📛", "Имя (FB)"),
    "fb_pic": ("🖼️", "Фото (FB)"),
    "fbid": ("🆔", "Facebook ID"),
    "fee": ("💵", "Комиссия"),
})
# 👥 Соцсети / 🏠 Адреса / 👤 Персональные данные / 💳 Финансы / 📄 Документы / 💻 Технические
FIELD_MAP.update({
    "files_added_date": ("📅", "Дата добавления файлов"),
    "final_diagnosis": ("🩺", "Окончательный диагноз"),
    "fine_amount": ("💵", "Сумма штрафа"),
    "fine_status": ("⚖️", "Статус штрафа"),
    "first_deposit_time": ("⏰", "Время первого депозита"),
    "first_loan_amount": ("💰", "Сумма первого кредита"),
    "first_loan_period": ("📆", "Срок первого кредита"),
    "first_name": ("📛", "Имя"),
    "first_name_lat": ("🔤", "Имя (латиница)"),
    "first_name_rus": ("🔤", "Имя (кириллица)"),
    "first_order": ("🛒", "Первый заказ"),
    "first_registration_region": ("🗺️", "Регион первой регистрации"),
    "first_registration_type": ("📄", "Тип первой регистрации"),
    "first_six": ("💳", "Первые 6 цифр карты"),
    "first_user_interaction": ("🤝", "Первое взаимодействие"),
    "firstname_2": ("📛", "Имя (вариант 2)"),
    "firsttotalcost": ("💰", "Первая общая стоимость"),
    "flag_abox": ("🚩", "Флаг ABOX"),
    "flag_digitalf22": ("🚩", "Флаг DigitalF22"),
    "flag_pep": ("🚩", "Флаг PEP"),
    "flat": ("🏠", "Квартира"),
    "flat_lit": ("🏠", "Квартира (литера)"),
    "flight_date": ("📅", "Дата рейса"),
    "flight_number": ("✈️", "Номер рейса"),
    "flight_signature": ("📝", "Подпись рейса"),
    "flight_time": ("⏰", "Время рейса"),
    "flights": ("✈️", "Рейсы"),
    "floor": ("🏢", "Этаж"),
    "flying_with": ("✈️", "Пассажиры вместе"),
    "fms": ("🏢", "ФМС"),
    "fname": ("📛", "Имя (сокр.)"),
    "followers": ("👥", "Подписчики"),
    "followers_count": ("🔢", "Количество подписчиков"),
    "following": ("➡️", "Подписки"),
    "force_pcn_days": ("📆", "Дни PCN"),
    "force_srv_days": ("📆", "Дни SRV"),
    "foreignLanguage": ("🈯", "Иностранный язык"),
    "form": ("📄", "Форма"),
    "forum_email": ("📧", "Email форума"),
    "forum_last": ("📅", "Последняя активность форума"),
    "forum_name": ("💬", "Имя на форуме"),
    "forum_pips": ("💬", "Очки форума"),
    "forum_post": ("💬", "Сообщение форума"),
    "forum_rank": ("🏅", "Ранг форума"),
    "forum_reputation": ("⭐", "Репутация форума"),
    "forum_time": ("⏰", "Время форума"),
    "forum_update": ("🔄", "Обновление форума"),
    "forum_warn": ("⚠️", "Предупреждение форума"),
    "forwarded_ip": ("🌐", "Переадресованный IP"),
    "foto": ("🖼️", "Фото"),
    "founder": ("👤", "Основатель"),
    "fraudsterList": ("🚨", "Список мошенников"),
    "free_chest_ip": ("🎁", "IP бесплатного сундука"),
    "free_day_times": ("📅", "Бесплатные дни"),
    "free_fast_chest": ("🎁", "Быстрый бесплатный сундук"),
    "free_last_date": ("📅", "Дата последнего бесплатного"),
    "friend_count": ("👥", "Количество друзей"),
    "friend_status": ("🤝", "Статус друга"),
    "friendcount": ("👥", "Количество друзей"),
    "friendreqcount": ("📨", "Запросы в друзья"),
    "friends_count": ("👥", "Количество друзей"),
    "friends_request_count": ("📨", "Количество запросов в друзья"),
    "from_img": ("🖼️", "Изображение источника"),
    "from_language": ("🈯", "Язык источника"),
    "frontpad_id": ("🆔", "Frontpad ID"),
})
# 👤 Персональные данные / 🏠 Адреса / 💳 Финансы / 📄 Документы / 🌐 Соцсети / 🏥 Здоровье / 💻 Технические

FIELD_MAP.update({
    "fssp_hit": ("⚖️", "Совпадение ФССП"),
    "full_name_after": ("📛", "ФИО после"),
    "full_name_before": ("📛", "ФИО до"),
    "full_name_licensee": ("📛", "ФИО лицензиата"),
    "full_name_of_the_trustee": ("📛", "ФИО доверенного лица"),
    "full_name_rus": ("📛", "ФИО (рус.)"),
    "full_name_ukr": ("📛", "ФИО (укр.)"),
    "full_with_opf": ("🏢", "Полное название с ОПФ"),
    "fullfamily": ("👨‍👩‍👧‍👦", "Семья полностью"),
    "fullname ранее": ("📛", "ФИО ранее"),
    "fullname_lat": ("🔤", "ФИО (латиница)"),
    "fullname_norm": ("📛", "ФИО нормализованное"),
    "fullname_ua": ("📛", "ФИО (UA)"),
    "fullname_user": ("📛", "ФИО пользователя"),
    "fund_provider": ("🏦", "Финансовый провайдер"),
    "games": ("🎮", "Игры"),
    "gardener": ("🌱", "Садовод"),
    "gardening_farming_buyer": ("🌾", "Покупатель сад/ферма"),
    "gemotest_id": ("🧪", "Гемотест ID"),
    "gifts": ("🎁", "Подарки"),
    "github": ("💻", "GitHub"),
    "give_reason": ("📝", "Причина"),
    "given_by": ("👤", "Выдано кем"),
    "given_date": ("📅", "Дата выдачи"),
    "given_place": ("📍", "Место выдачи"),
    "gkb_upload_date": ("📅", "Дата загрузки ГКБ"),
    "global_name": ("🌐", "Глобальное имя"),
    "golf_enthusiasts": ("⛳", "Любители гольфа"),
    "goods": ("📦", "Товары"),
    "goods2": ("📦", "Товары 2"),
    "google": ("🔎", "Google"),
    "google_email": ("📧", "Google Email"),
    "google_id": ("🆔", "Google ID"),
    "google_plus": ("➕", "Google Plus"),
    "googleid": ("🆔", "Google ID"),
    "gpg": ("🔐", "GPG"),
    "gpg_name": ("🔐", "Имя GPG"),
    "gr_weight": ("⚖️", "Вес (граммы)"),
    "graduating_department": ("🎓", "Выпускающая кафедра"),
    "graduation": ("🎓", "Выпуск"),
    "graduation_year": ("📅", "Год выпуска"),
    "gravatar": ("🖼️", "Gravatar"),
    "groupId": ("🆔", "ID группы"),
    "groupName": ("👥", "Название группы"),
    "groupType": ("📄", "Тип группы"),
    "groupUrl": ("🔗", "Ссылка группы"),
    "group_number": ("🔢", "Номер группы"),
    "growth": ("📏", "Рост"),
    "guarantor_income": ("💵", "Доход поручителя"),
    "guarantor_residence": ("🏠", "Адрес поручителя"),
    "guarantors": ("👥", "Поручители"),
    "gubern": ("🏛️", "Губернский орган"),
    "hair_color": ("💇", "Цвет волос"),
    "hasCoverPhoto": ("🖼️", "Есть обложка"),
    "has_fbid": ("📘", "Есть Facebook ID"),
    "has_googleid": ("🔎", "Есть Google ID"),
    "has_mobile": ("📱", "Есть мобильный"),
    "has_opened_credits": ("💳", "Открытые кредиты"),
    "has_opened_loans": ("💳", "Открытые займы"),
    "has_photo": ("🖼️", "Есть фото"),
    "has_plus": ("➕", "Есть Plus"),
    "has_sign": ("✍️", "Есть подпись"),
    "hash": ("🔑", "Хэш"),
    "have_car": ("🚗", "Есть автомобиль"),
    "have_kids": ("👶", "Есть дети"),
    "hd_can": ("📺", "HD канал"),
    "header": ("📝", "Заголовок"),
    "heading": ("📝", "Заголовок (heading)"),
    "health_institution_contributor": ("🏥", "Сотрудник мед. учреждения"),
    "height": ("📏", "Рост"),
    "hightech_leader": ("🤖", "Лидер хай-тек"),
    "hobby": ("🎨", "Хобби"),
    "home": ("🏠", "Дом"),
    "home_address": ("🏠", "Домашний адрес"),
    "home_decorating_enthusiast": ("🛋️", "Любитель декора"),
    "home_heat": ("🔥", "Отопление дома"),
    "home_page": ("🌐", "Домашняя страница"),
    "home_phone": ("☎️", "Домашний телефон"),
    "home_purchase_day": ("📅", "День покупки дома"),
    "home_purchase_month": ("📅", "Месяц покупки дома"),
    "home_purchase_price": ("💰", "Цена покупки дома"),
    "home_purchase_year": ("📅", "Год покупки дома"),
    "home_swimming_pool": ("🏊", "Бассейн дома"),
    "home_town": ("🏘️", "Родной город"),
    "home_year_built": ("🏗️", "Год постройки дома"),
    "homepage": ("🌐", "Домашняя страница"),
    "hospital": ("🏥", "Больница"),
    "hospital_data_2007": ("📊", "Данные больницы 2007"),
    "host": ("💻", "Хост"),
    "house": ("🏠", "Дом"),
    "house_corpus_flat": ("🏠", "Корпус/квартира"),
    "house_flat": ("🏠", "Квартира в доме"),
    "house_lit": ("🏠", "Литера дома"),
    "house_living_persons_number": ("👥", "Жильцы дома"),
    "housing": ("🏠", "Жильё"),
    "hr_business_partner": ("💼", "HR бизнес-партнёр"),
    "husband": ("👨", "Муж"),
    "ib_scheme_id": ("🆔", "IB схема ID"),
    "ib_scheme_valid": ("✅", "IB схема валидна"),
    "icq": ("💬", "ICQ"),
    "icq_id": ("💬", "ICQ ID"),
    "icq_num": ("💬", "ICQ номер"),
    "id": ("🆔", "ID"),
    "id1": ("🆔", "ID1"),
    "id_card_issue_date": ("📅", "Дата выдачи ID-карты"),
    "id_card_issued_by": ("🏢", "Кем выдана ID-карта"),
    "id_card_number": ("🆔", "Номер ID-карты"),
    "id_courier": ("🚚", "ID курьера"),
    "id_user": ("🆔", "ID пользователя"),
    "ident_num": ("🆔", "Идентификационный номер"),
    "identif_r": ("🆔", "Идентификатор R"),
    "identityIssuer": ("🏢", "Орган, выдавший ID"),
    "idfromcrm": ("🆔", "ID из CRM"),
    "idorgfromcrm": ("🏢", "ID организации из CRM"),
    "illness": ("🤒", "Заболевание"),
    "image": ("🖼️", "Изображение"),
    "imei": ("📱", "IMEI"),
    "imgUrl": ("🖼️", "Ссылка на изображение"),
    "immunization_date": ("💉", "Дата вакцинации"),
    "importance_deg": ("⭐", "Степень важности"),
    "imsi": ("📱", "IMSI"),
})
# ⚠️ Инциденты / 💳 Финансы / 🏠 Адреса / 👤 Персональные данные / 🏥 Здоровье / 🌐 Соцсети / 💻 Технические
FIELD_MAP.update({
    "incident": ("⚠️", "Инцидент"),
    "incident_date": ("📅", "Дата инцидента"),
    "incident_details": ("📝", "Детали инцидента"),
    "income": ("💵", "Доход"),
    "income_info": ("💵", "Информация о доходе"),
    "income_year": ("📅", "Год дохода"),
    "index": ("🏤", "Почтовый индекс"),
    "index_house": ("🏠", "Индекс дома"),
    "index_to_ccode": ("🔢", "Индекс к коду"),
    "index_ufps_to_ccode": ("🔢", "Индекс УФПС к коду"),
    "industry": ("🏭", "Отрасль"),
    "inferred": ("💡", "Выведено (inferred)"),
    "info": ("ℹ️", "Информация"),
    "information_cancellation": ("❌", "Отмена информации"),
    "information_suspension_resumption": ("🔄", "Приостановка/возобновление информации"),
    "initiator": ("👤", "Инициатор"),
    "inn_check_result": ("✅", "Результат проверки ИНН"),
    "inn_date": ("📅", "Дата ИНН"),
    "inn_region": ("🗺️", "Регион ИНН"),
    "inn_status": ("📄", "Статус ИНН"),
    "input_date": ("📅", "Дата ввода"),
    "input_field_location": ("📍", "Местоположение поля ввода"),
    "inserted": ("📥", "Вставлено"),
    "insta_id": ("📸", "Instagram ID"),
    "instagram": ("📸", "Instagram"),
    "install_date": ("📅", "Дата установки"),
    "installation_address": ("🏠", "Адрес установки"),
    "installer": ("👷", "Установщик"),
    "institute": ("🎓", "Институт"),
    "institution_name": ("🎓", "Название учреждения"),
    "insurance_amount": ("💵", "Сумма страховки"),
    "insurance_company": ("🏢", "Страховая компания"),
    "insurance_number": ("🆔", "Номер страховки"),
    "insurance_object": ("📦", "Объект страхования"),
    "insurance_policy": ("📄", "Страховой полис"),
    "insurance_policy_date": ("📅", "Дата полиса"),
    "insurance_type": ("📄", "Тип страховки"),
    "insured": ("👤", "Застрахованный"),
    "insurer": ("🏢", "Страховщик"),
    "intelligence_id": ("🕵️", "ID разведки"),
    "intercom": ("📞", "Домофон"),
})
# 💳 Финансы / 🌐 IP и сеть / 👤 Статусы / 📄 Документы / 💼 Работа
FIELD_MAP.update({
    "interest_amount": ("💵", "Сумма процентов"),
    "interest_rate_per_day": ("📈", "Процентная ставка в день"),
    "interests": ("⭐", "Интересы"),
    "internal_country": ("🌐", "Внутренняя страна"),
    "internal_id": ("🆔", "Внутренний ID"),
    "internal_region": ("🗺️", "Внутренний регион"),
    "internal_time_zone": ("⏰", "Внутренний часовой пояс"),
    "internetid": ("🌐", "Internet ID"),
    "invited_by_user_profile": ("👤", "Приглашён пользователем"),
    "inviter_id": ("🆔", "ID пригласившего"),
    "ip2": ("🌐", "IP2"),
    "ipCountry": ("🌐", "Страна по IP"),
    "ip_address": ("💻", "IP-адрес"),
    "ip_country": ("🌐", "Страна IP"),
    "ip_date": ("📅", "Дата IP"),
    "ip_info": ("ℹ️", "Информация об IP"),
    "ip_login_two_fas": ("🔐", "IP вход (2FA)"),
    "ip_state": ("🗺️", "Регион IP"),
    "ipn": ("💳", "IPN"),
    "ips": ("🌐", "IP-адреса"),
    "ipset": ("🌐", "IP-сет"),
    "isApproved": ("✅", "Одобрен"),
    "isBlocked": ("⛔", "Заблокирован"),
    "isBot": ("🤖", "Бот"),
    "isDeleted": ("🗑️", "Удалён"),
    "isPreauth": ("🔑", "Предавторизация"),
    "isPremiumChat": ("💬", "Премиум-чат"),
    "isRemoteWork": ("💻", "Удалённая работа"),
    "isSupervisor": ("👔", "Руководитель"),
    "is_address": ("🏠", "Это адрес"),
    "is_appointments_notification_manage_enabled": ("🔔", "Уведомления о встречах включены"),
    "is_bankrupt": ("⚖️", "Банкрот"),
    "is_banned": ("🚫", "Забанен"),
    "is_blocked": ("⛔", "Заблокирован"),
    "is_closed": ("🔒", "Закрыт"),
    "is_commercial": ("🏢", "Коммерческий"),
    "is_company": ("🏢", "Компания"),
    "is_dead": ("⚰️", "Умер"),
    "is_deleted": ("🗑️", "Удалён"),
    "is_email": ("📧", "Это email"),
    "is_favorite": ("⭐", "Избранное"),
    "is_filtered": ("⚙️", "Отфильтровано"),
    "is_freedom": ("🕊️", "Свобода"),
    "is_friend": ("🤝", "Друг"),
    "is_gto": ("🏅", "ГТО"),
    "is_hd_cape": ("🧥", "HD плащ"),
    "is_hd_skin": ("🧍", "HD скин"),
    "is_hidden_from_feed": ("🙈", "Скрыт из ленты"),
    "is_large_family": ("👨‍👩‍👧‍👦", "Многодетная семья"),
    "is_location": ("📍", "Это локация"),
    "is_location4tax": ("💰", "Локация для налогов"),
    "is_married": ("💍", "Женат/замужем"),
    "is_new_card": ("💳", "Новая карта"),
    "is_not_working": ("❌", "Не работает"),
    "is_payer": ("💳", "Плательщик"),
    "is_pensioner": ("👴", "Пенсионер"),
    "is_phone": ("📱", "Это телефон"),
    "is_phone_confirmed": ("✅", "Телефон подтверждён"),
    "is_poor_family": ("🏚️", "Малоимущая семья"),
    "is_premium": ("💎", "Премиум"),
    "is_profile_name": ("📛", "Имя профиля"),
    "is_resident": ("🏠", "Резидент"),
    "is_retiree": ("👴", "Пенсионер"),
    "is_rso": ("🏢", "РСО"),
    "is_translator": ("🌐", "Переводчик"),
    "is_unemployed": ("📉", "Безработный"),
    "is_verified": ("✔️", "Верифицирован"),
    "is_working": ("💼", "Работает"),
    "is_young_army": ("🎖️", "Юнармия"),
    "is_zip": ("🏤", "Почтовый индекс"),
    "issuance_date": ("📅", "Дата выдачи"),
    "issueAuthority": ("🏢", "Орган выдачи"),
    "issueauthority": ("🏢", "Орган выдачи"),
    "issued": ("📄", "Выдано"),
    "issued_by_the_title_deed": ("📄", "Выдано по правоуст. док."),
    "issuedate": ("📅", "Дата выдачи"),
    "issuer": ("🏢", "Эмитент"),
    "issuing_authority": ("🏢", "Орган выдачи"),
    "issuing_center": ("🏢", "Центр выдачи"),
    "isyp": ("❓", "isyp"),
    "item": ("📦", "Элемент"),
    "items": ("📦", "Элементы"),
    "jabber": ("💬", "Jabber"),
    "job": ("💼", "Работа"),
    "job_category": ("💼", "Категория работы"),
    "job_city": ("🏙️", "Город работы"),
    "job_facility": ("🏢", "Рабочее место"),
    "job_processing_history": ("📊", "История обработки работы"),
    "job_profiling_result": ("📊", "Результат профилирования работы"),
    "job_title": ("💼", "Должность"),
    "job_vacancy": ("📄", "Вакансия"),
    "joinStatus": ("🔗", "Статус присоединения"),
    "join_timestamp": ("📅", "Дата присоединения"),
    "joindate": ("📅", "Дата вступления"),
    "joined": ("🤝", "Присоединился"),
    "joinedPhones": ("📱", "Привязанные телефоны"),
    "jurisdiction": ("⚖️", "Юрисдикция"),
    "kadastr": ("📜", "Кадастр"),
    "karta_pn": ("💳", "Карта ПН"),
    "kato_code": ("🔢", "Код КАТО"),
    "kfs_code": ("🔢", "Код КФС"),
    "kfs_name": ("🏢", "Название КФС"),
    "kod_org": ("🏢", "Код организации"),
    "korpus": ("🏠", "Корпус"),
    "krp_code": ("🔢", "Код КРП"),
    "krp_name": ("🏢", "Название КРП"),
    "kse_code": ("🔢", "Код КСЭ"),
    "kse_name": ("🏢", "Название КСЭ"),
    "kycStatuses": ("✅", "Статусы KYC"),
})
# 💳 Финансы / 🌐 IP и сеть / 👤 Статусы / 📄 Документы / 💼 Работа / 🏠 Адреса
FIELD_MAP.update({
    "l_address": ("🏠", "Адрес (L)"),
    "l_date": ("📅", "Дата (L)"),
    "l_name": ("📛", "Имя (L)"),
    "l_number": ("🔢", "Номер (L)"),
    "l_series": ("🔢", "Серия (L)"),
    "l_type": ("📄", "Тип (L)"),
    "landline": ("☎️", "Стационарный телефон"),
    "language": ("🈯", "Язык"),
    "lastActivityDate": ("📅", "Дата последней активности"),
    "lastChangeDate": ("📅", "Дата последнего изменения"),
    "lastFour": ("🔢", "Последние 4 цифры"),
    "lastLogin": ("🔑", "Последний вход"),
    "lastName": ("📛", "Фамилия"),
    "lastOpenDate": ("📅", "Дата последнего открытия"),
    "lastSeen": ("👀", "Последний раз в сети"),
    "lastSessionDay": ("📅", "Последний день сессии"),
    "lastUpdate": ("📅", "Последнее обновление"),
    "lastVisit": ("👀", "Последний визит"),
    "last_activity_date": ("📅", "Дата последней активности"),
    "last_change": ("📅", "Последнее изменение"),
    "last_four": ("🔢", "Последние 4 цифры"),
    "last_ip": ("🌐", "Последний IP"),
    "last_ip_country": ("🗺️", "Страна последнего IP"),
    "last_login": ("🔑", "Последний вход"),
    "last_name": ("📛", "Фамилия"),
    "last_order_date": ("📅", "Дата последнего заказа"),
    "last_payment_date": ("💳", "Дата последнего платежа"),
    "last_seen": ("👀", "Последний раз в сети"),
    "last_update": ("📅", "Последнее обновление"),
    "last_visit": ("👀", "Последний визит"),
    "lastname": ("📛", "Фамилия"),
    "latitude": ("🧭", "Широта"),
    "law": ("⚖️", "Закон"),
    "law_date": ("📅", "Дата закона"),
    "law_number": ("📜", "Номер закона"),
    "law_status": ("⚖️", "Статус закона"),
    "law_type": ("📄", "Тип закона"),
    "lawsuit": ("⚖️", "Судебное дело"),
    "lawsuit_date": ("📅", "Дата судебного дела"),
    "lawsuit_number": ("📜", "Номер судебного дела"),
    "lawsuit_status": ("⚖️", "Статус судебного дела"),
    "lawsuit_type": ("📄", "Тип судебного дела"),
    "layout": ("📐", "Макет"),
    "lead_id": ("🆔", "ID лида"),
    "leader": ("👔", "Лидер"),
    "leadsource": ("📈", "Источник лида"),
    "leads": ("📊", "Лиды"),
    "learning": ("📚", "Обучение"),
    "leave_date": ("📅", "Дата ухода"),
    "legal_address": ("🏢", "Юридический адрес"),
    "legal_entity": ("🏢", "Юридическое лицо"),
    "legal_form": ("📄", "Правовая форма"),
    "legal_name": ("🏢", "Юридическое название"),
    "license": ("📄", "Лицензия"),
    "license_date": ("📅", "Дата лицензии"),
    "license_number": ("🔢", "Номер лицензии"),
    "license_status": ("⚖️", "Статус лицензии"),
    "license_type": ("📄", "Тип лицензии"),
    "licensor": ("👤", "Лицензиар"),
    "life_status": ("❤️", "Статус жизни"),
    "limit": ("📊", "Лимит"),
    "limit_amount": ("💵", "Сумма лимита"),
    "limit_date": ("📅", "Дата лимита"),
    "limit_status": ("⚖️", "Статус лимита"),
    "limit_type": ("📄", "Тип лимита"),
    "line": ("📏", "Линия"),
    "link": ("🔗", "Ссылка"),
    "linkedin": ("💼", "LinkedIn"),
    "list": ("📋", "Список"),
    "list_date": ("📅", "Дата списка"),
    "list_number": ("🔢", "Номер списка"),
    "list_status": ("⚖️", "Статус списка"),
    "list_type": ("📄", "Тип списка"),
    "liter": ("🧪", "Литр"),
    "living_address": ("🏠", "Адрес проживания"),
    "living_area": ("📐", "Жилая площадь"),
    "living_city": ("🏙️", "Город проживания"),
    "living_country": ("🌍", "Страна проживания"),
    "living_region": ("🗺️", "Регион проживания"),
    "living_status": ("🏠", "Статус проживания"),
    "loan": ("💳", "Кредит"),
    "loan_amount": ("💰", "Сумма кредита"),
    "loan_date": ("📅", "Дата кредита"),
    "loan_number": ("🔢", "Номер кредита"),
    "loan_status": ("⚖️", "Статус кредита"),
    "loan_type": ("📄", "Тип кредита"),
    "locality": ("🏘️", "Населённый пункт"),
    "location": ("📍", "Локация"),
    "location_type": ("📍", "Тип локации"),
    "login": ("🔑", "Логин"),
    "login_attempts": ("🔑", "Попытки входа"),
    "logo": ("🖼️", "Логотип"),
    "longitude": ("🧭", "Долгота"),
})
# 📅 Даты / 👤 Персональные данные / 📄 Документы / 💬 Уведомления / 💳 Финансы / 🏢 Организации / 💻 Технические
FIELD_MAP.update({
    "lastdate": ("📅", "Последняя дата"),
    "nickname": ("📛", "Никнейм"),
    "nominated_by": ("👤", "Номинирован пользователем"),
    "nompsp": ("❓", "nompsp"),
    "nomsac": ("❓", "nomsac"),
    "note": ("📝", "Заметка"),
    "notepad": ("📒", "Блокнот"),
    "notification_number": ("🔔", "Номер уведомления"),
    "notifications": ("🔔", "Уведомления"),
    "notify_login_new_ip": ("🌐", "Уведомление о новом IP входе"),
    "notify_sms": ("📱", "SMS-уведомление"),
    "npt": ("❓", "npt"),
    "num_followers": ("👥", "Количество подписчиков"),
    "num_following": ("➡️", "Количество подписок"),
    "number_booking_last_30": ("📅", "Бронирований за 30 дней"),
    "number_bookings_ever": ("📊", "Всего бронирований"),
    "number_diag_card": ("📄", "Номер диагностической карты"),
    "number_document": ("📄", "Номер документа"),
    "number_of_payments": ("💳", "Количество платежей"),
    "number_orders": ("📦", "Количество заказов"),
    "number_spaces_ever": ("📊", "Всего мест"),
    "number_spaces_last_30": ("📅", "Мест за 30 дней"),
    "occ": ("💼", "Занятость"),
    "occupation": ("💼", "Профессия"),
    "occupation_group": ("👥", "Группа профессий"),
    "office": ("🏢", "Офис"),
    "oid": ("🆔", "OID"),
    "ok": ("✅", "OK"),
    "ok_id": ("🆔", "OK ID"),
    "okato_code": ("🔢", "Код ОКАТО"),
    "oktmo_code": ("🔢", "Код ОКТМО"),
    "okved": ("🏭", "ОКВЭД"),
    "okved_code": ("🔢", "Код ОКВЭД"),
    "okved_name": ("🏭", "Название ОКВЭД"),
    "old": ("📜", "Старое значение"),
    "old_address": ("🏠", "Старый адрес"),
    "old_foreign_passport": ("🛂", "Старый загранпаспорт"),
    "old_license_plate": ("🚘", "Старый номерной знак"),
    "old_pasport_number": ("🛂", "Старый номер паспорта"),
    "old_passport_given_by": ("🏢", "Кем выдан старый паспорт"),
    "old_passport_issued_at": ("📅", "Дата выдачи старого паспорта"),
    "old_passport_serie": ("🔢", "Серия старого паспорта"),
    "old_registration_sign": ("📄", "Старый регистрационный знак"),
    "old_sv_number": ("🔢", "Старый номер свидетельства"),
    "old_uk_info": ("📄", "Старые данные UK"),
    "old_username": ("📛", "Старое имя пользователя"),
    "omnichat_id": ("💬", "Omnichat ID"),
    "omnidesk_id": ("💻", "Omnidesk ID"),
    "oms": ("🏥", "ОМС"),
    "on_avito_from": ("📅", "На Авито с"),
    "online": ("🌐", "Онлайн"),
    "online_app": ("📱", "Онлайн-приложение"),
    "online_mobile": ("📱", "Онлайн-мобильный"),
    "operation": ("⚙️", "Операция"),
    "operation_date": ("📅", "Дата операции"),
    "operation_type": ("📄", "Тип операции"),
    "operator": ("👤", "Оператор"),
    "operator_code": ("🔢", "Код оператора"),
    "operator_order_url": ("🔗", "Ссылка заказа оператора"),
    "operator_price_rub": ("💵", "Цена в рублях"),
    "operator_price_usd": ("💵", "Цена в долларах"),
    "opportunity_seekers": ("🔍", "Ищущие возможности"),
    "orderCurrency": ("💱", "Валюта заказа"),
    "orderSum": ("💰", "Сумма заказа"),
    "order_date": ("📅", "Дата заказа"),
    "order_description": ("📝", "Описание заказа"),
    "order_details": ("📄", "Детали заказа"),
    "order_ip": ("🌐", "IP заказа"),
    "order_time": ("⏰", "Время заказа"),
    "orders": ("📦", "Заказы"),
    "orders_count": ("🔢", "Количество заказов"),
    "org_phone": ("📞", "Телефон организации"),
    "organ_name": ("🏢", "Название органа"),
    "organ_title": ("🏢", "Звание органа"),
    "organisation": ("🏢", "Организация"),
    "organization": ("🏢", "Организация"),
    "organization_id": ("🆔", "ID организации"),
    "organization_name": ("🏢", "Название организации"),
    "organizations": ("🏢", "Организации"),
    "orgns_organizations_id": ("🆔", "ID организации ORGNS"),
    "origin": ("🌍", "Происхождение"),
    "os": ("💻", "ОС"),
    "os_family": ("💻", "Семейство ОС"),
    "os_name": ("💻", "Название ОС"),
    "os_version": ("💻", "Версия ОС"),
    "other_information": ("ℹ️", "Другая информация"),
    "otp_date": ("📅", "Дата OTP"),
    "outcome": ("📊", "Результат"),
    "outdoor_enthusiast": ("🌲", "Любитель активного отдыха"),
    "pastes": ("📄", "Вставки"),
    "patient_age_group": ("🏥", "Возрастная группа пациента"),
    "pepactivate": ("⚙️", "Активация PEP"),
    "percent_year": ("📈", "Процент годовых"),
    "period": ("📅", "Период"),
    "personal_data_added_date": ("📅", "Дата добавления персональных данных"),
    "personal_fax": ("📠", "Личный факс"),
    "personal_icq": ("💬", "Личный ICQ"),
    "personal_info": ("👤", "Личная информация"),
    "personal_mailbox": ("📮", "Личный почтовый ящик"),
    "personal_notes": ("📝", "Личные заметки"),
    "personal_pager": ("📟", "Личный пейджер"),
    "personal_www": ("🌐", "Личный сайт"),
    "persons_details": ("👥", "Данные персон"),
    "platform": ("💻", "Платформа"),
    "platform_family_reg": ("💻", "Регистрация платформы"),
    "playstation": ("🎮", "PlayStation"),
    "pmtotal": ("💰", "Общая сумма платежей"),
    "postalcode": ("🏤", "Почтовый индекс"),
    "pozyvnoi": ("📛", "Позывной"),
    "previous_conviction": ("⚖️", "Судимость"),
    "previous_country": ("🌍", "Предыдущая страна"),
    "property_form_id": ("📄", "ID формы собственности"),
    "props_group_id": ("🆔", "ID группы свойств"),
    "punkt_unsubscribe": ("📭", "Отписка по пункту"),
    "qq_id": ("💬", "QQ ID"),
    "qr": ("🔳", "QR-код"),
    "question": ("❓", "Вопрос"),
    "quote": ("💬", "Цитата"),
    "quotes": ("💬", "Цитаты"),
    "rab_records_count": ("📊", "Количество записей РАБ"),
    "raion_unsubscribe": ("📭", "Отписка по району"),
    "rating": ("⭐", "Рейтинг"),
    "russin_language_level": ("🈯", "Уровень русского языка"),
    "sdacha": ("💵", "Сдача"),
})

# 📅 Даты / 👤 Персональные данные / 📄 Документы / 💬 Уведомления / 💳 Финансы / 🏢 Организации / 💻 Технические
FIELD_MAP.update({
    "sdacha": ("💵", "Сдача"),
    "section": ("📂", "Раздел"),
    "section_id": ("🆔", "ID раздела"),
    "section_name": ("📂", "Название раздела"),
    "uldomkv": ("🏠", "Улица/дом/квартира"),
    "userwho": ("👤", "Пользователь"),
    "wo": ("❓", "wo"),
})
# 📅 Даты / 👤 Персональные данные / 💬 Сообщения / 🎮 Игры / 💳 Финансы / 💻 Технические
FIELD_MAP.update({
    "female_merch_buyer": ("🛍️", "Женщина-покупатель"),
    "land": ("🌍", "Земля"),
    "lang": ("🈯", "Язык"),
    "lang_code": ("🔤", "Код языка"),
    "langs": ("🈯", "Языки"),
    "language_code": ("🔤", "Код языка"),
    "languages": ("🈯", "Языки"),
    "lastActivityAt": ("📅", "Последняя активность"),
    "lastMsgTime": ("💬", "Время последнего сообщения"),
    "last_activity": ("📅", "Последняя активность"),
    "last_booking": ("📅", "Последнее бронирование"),
    "last_character_name": ("🎮", "Имя последнего персонажа"),
    "last_claimed_at": ("📅", "Дата последнего получения"),
    "last_date": ("📅", "Последняя дата"),
    "last_fail_login_date": ("❌", "Дата неудачного входа"),
    "last_free_chest": ("🎁", "Последний бесплатный сундук"),
    "last_join": ("🤝", "Последнее присоединение"),
    "last_login_at": ("🔑", "Последний вход"),
    "last_login_date": ("📅", "Дата последнего входа"),
    "last_login_try": ("🔑", "Попытка входа"),
    "last_message_at": ("💬", "Дата последнего сообщения"),
    "last_modified": ("✏️", "Последнее изменение"),
    "last_modified_date": ("📅", "Дата последнего изменения"),
    "last_name_changed": ("📛", "Изменение фамилии"),
    "last_name_lat": ("🔤", "Фамилия (латиница)"),
    "last_name_rus": ("📛", "Фамилия (кириллица)"),
    "last_post": ("💬", "Последний пост"),
    "last_privmsg_date": ("📅", "Дата последнего личного сообщения"),
    "last_punishment": ("⚖️", "Последнее наказание"),
    "last_quit": ("🚪", "Последний выход"),
    "last_selected_payment_type": ("💳", "Последний выбранный способ оплаты"),
    "last_sign_in_at": ("🔑", "Дата входа"),
    "last_sign_in_ip": ("🌐", "IP последнего входа"),
    "last_time_star": ("⭐", "Последняя звезда"),
    "last_view": ("👀", "Последний просмотр"),
    "last_visit_date": ("📅", "Дата последнего визита"),
    "last_visited_at": ("📅", "Дата последнего посещения"),
    "last_vote_notifer": ("🗳️", "Уведомление о последнем голосовании"),
    "lastactive": ("📅", "Последняя активность"),
})

import React from 'react';

const HomePage = () => {
  return (
    <div style={{ padding: '20px', maxWidth: '1200px', margin: '0 auto' }}>
      <h2>Добро пожаловать в интернет-магазин! 🎉</h2>

      <div style={{
        background: '#e3f2fd',
        padding: '20px',
        borderRadius: '8px',
        margin: '20px 0'
      }}>
        <h3>🚀 Фронтенд на React успешно создан!</h3>
        <p>Теперь мы можем начать разработку интерфейса магазина.</p>
      </div>

      <div style={{ display: 'flex', gap: '20px', flexWrap: 'wrap', marginTop: '30px' }}>
        {[
          { title: '🛒 Корзина', desc: 'Добавляйте товары и оформляйте заказы' },
          { title: '📦 Каталог', desc: 'Просмотр всех товаров с фильтрами' },
          { title: '👤 Профиль', desc: 'Личный кабинет пользователя' },
          { title: '🔐 Авторизация', desc: 'Регистрация и вход в систему' },
        ].map((item, index) => (
          <div key={index} style={{
            flex: '1 1 200px',
            background: 'white',
            padding: '20px',
            borderRadius: '8px',
            boxShadow: '0 2px 8px rgba(0,0,0,0.1)'
          }}>
            <h4>{item.title}</h4>
            <p>{item.desc}</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default HomePage;
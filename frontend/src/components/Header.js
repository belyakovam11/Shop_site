import React from 'react';
import { Link } from 'react-router-dom';

const Header = () => {
  return (
    <header style={{
      padding: '20px',
      background: '#1976d2',
      color: 'white',
      boxShadow: '0 2px 4px rgba(0,0,0,0.1)'
    }}>
      <div style={{ maxWidth: '1200px', margin: '0 auto', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <h1 style={{ margin: 0 }}>
          <Link to="/" style={{ color: 'white', textDecoration: 'none' }}>
            🛍️ Интернет-магазин
          </Link>
        </h1>
        <nav>
          <Link to="/" style={{ color: 'white', margin: '0 10px', textDecoration: 'none' }}>Главная</Link>
          <Link to="/catalog" style={{ color: 'white', margin: '0 10px', textDecoration: 'none' }}>Каталог</Link>
          <Link to="/cart" style={{ color: 'white', margin: '0 10px', textDecoration: 'none' }}>Корзина</Link>
        </nav>
      </div>
    </header>
  );
};

export default Header;
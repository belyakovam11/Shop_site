import React from 'react';

const Footer = () => {
  return (
    <footer style={{
      padding: '20px',
      background: '#f5f5f5',
      textAlign: 'center',
      marginTop: 'auto',
      borderTop: '1px solid #ddd'
    }}>
      <div style={{ maxWidth: '1200px', margin: '0 auto' }}>
        <p style={{ margin: 0 }}>
          © {new Date().getFullYear()} Интернет-магазин.
          Разработано на Django + React
        </p>
        <p style={{ margin: '5px 0 0 0', fontSize: '14px', color: '#666' }}>
          Бэкенд: http://localhost:8000 | Фронтенд: http://localhost:3000
        </p>
      </div>
    </footer>
  );
};

export default Footer;
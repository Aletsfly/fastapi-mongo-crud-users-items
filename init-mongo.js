// Selecciona la base de datos que especificaste en tu archivo .env
// Si no existe, MongoDB la creará
db = db.getSiblingDB('storedb');

// Crea el usuario administrador de la aplicación
db.createUser({
  user: 'admin',
  pwd: 'adminpassword', // ¡Usa una contraseña segura en un entorno real!
  roles: [
    {
      role: 'readWrite', // Rol que permite leer y escribir
      db: 'storedb',
    },
  ],
});

// Crea el usuario de solo lectura
db.createUser({
  user: 'onlyuser',
  pwd: 'userpassword', // ¡Usa una contraseña segura en un entorno real!
  roles: [
    {
      role: 'read', // Rol que solo permite leer
      db: 'storedb',
    },
  ],
});
// Shared live database (Firebase Realtime Database). Every phone reads/writes here, so
// votes, finalise/remove, new items and categories show up for everyone within a second or two.
// Leave databaseURL empty to fall back to "this device only" mode.
window.FIREBASE_CONFIG = {
  databaseURL: "https://household-shopping-list-b09ab-default-rtdb.asia-southeast1.firebasedatabase.app"
};


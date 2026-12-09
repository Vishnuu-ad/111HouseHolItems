// Shared live database (Firebase Realtime Database). Every phone reads/writes here, so
// votes, finalise/remove, new items and categories show up for everyone within a second or two.
// Leave databaseURL empty to fall back to "this device only" mode.
window.FIREBASE_CONFIG = {
  databaseURL: "https://household-shopping-list-b09ab-default-rtdb.asia-southeast1.firebasedatabase.app"
};

// Address of the link-lookup service (see worker/README.md). Safe to be public: it holds no secrets.
// Leave empty to use only the free fallback lookup.
window.LOOKUP_API = "https://household-link-lookup.vishnuu-ad.workers.dev";

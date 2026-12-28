
import { initializeApp } from "https://www.gstatic.com/firebasejs/13.5.1/firebase-app.js";

import { getAuth } from "https://www.gstatic.com/firebasejs/13.5.1/firebase-auth.js";

import { getFirestore } from "https://www.gstatic.com/firebasejs/13.5.1/firebase-firestore.js";

const firebaseConfig = {
  apiKey: "AIzaSyB0Yn9caaZibrLm9Rm7lFPvN1GGgipTETs",
  authDomain: "philips-7d44b.firebaseapp.com",
  projectId: "philips-7d44b",
  storageBucket: "philips-7d44b.firebasestorage.app",
  messagingSenderId: "982813395161",
  appId: "1:982813395161:web:74d8133d8d0b4d75b696c8",
  measurementId: "G-K8FLMXZD92"
};

const app = initializeApp(firebaseConfig);

export const auth = getAuth(app);
export const db = getFirestore(app);

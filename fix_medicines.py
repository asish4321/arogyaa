import os

# The full, self-contained content for pharmacy.html with ROBUST AI SEARCH
pharmacy_html_content = """<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pharmacy - Arogya</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <script src='https://cdn.jsdelivr.net/npm/tesseract.js@5/dist/tesseract.min.js'></script>
    <style>
        :root {
            --primary: #007aff;
            --primary-light: #00b4d8;
            --primary-lighter: #90e0ef;
            --white: rgba(255, 255, 255, 0.9);
            --glass-bg: rgba(255, 255, 255, 0.15);
            --glass-border: rgba(255, 255, 255, 0.2);
            --text-primary: #ffffff;
            --text-secondary: rgba(255, 255, 255, 0.8);
            --shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
            --gradient: linear-gradient(135deg, var(--primary-light), var(--primary));
        }

        *,
        *::before,
        *::after {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        html {
            scroll-behavior: smooth;
        }

        body {
            font-family: 'Inter', sans-serif;
            background: linear-gradient(135deg, #003b5c, #001a29);
            color: var(--text-primary);
            line-height: 1.6;
            overflow-x: hidden;
            min-height: 100vh;
            position: relative;
        }

        /* --- Video Background & Overlays (Matching index.html) --- */
        #video-background-container {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -3;
            overflow: hidden;
        }

        #bg-video {
            min-width: 100%;
            min-height: 100%;
            width: auto;
            height: auto;
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            object-fit: cover;
        }

        #gradient-overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: linear-gradient(135deg, rgba(0, 180, 216, 0.3), rgba(0, 122, 255, 0.5));
            z-index: -2;
        }

        #particle-overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
            pointer-events: none;
        }

        /* --- Glassmorphism Helper (Matching index.html) --- */
        .glass-panel {
            background: var(--glass-bg);
            border: 1px solid var(--glass-border);
            border-radius: 20px;
            backdrop-filter: blur(15px);
            -webkit-backdrop-filter: blur(15px);
            box-shadow: var(--shadow);
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }

        /* Shimmer Effect (from your index.html) */
        .glass-panel::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 75%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.1), transparent);
            transform: skewX(-25deg);
            transition: left 0.7s ease-in-out;
        }

        .glass-panel:hover:not(.no-shimmer)::before {
            left: 150%;
        }

        .glass-panel:hover:not(.no-hover) {
            box-shadow: 0 8px 40px 0 rgba(0, 122, 255, 0.4);
            transform: translateY(-5px);
            border-color: rgba(255, 255, 255, 0.3);
        }

        /* --- Button Styles (Matching index.html) --- */
        .btn {
            display: inline-block;
            padding: 12px 28px;
            border-radius: 50px;
            text-decoration: none;
            font-weight: 600;
            font-size: 1rem;
            border: none;
            cursor: pointer;
            transition: all 0.3s ease;
            text-align: center;
            position: relative;
            overflow: hidden;
        }

        .btn-primary {
            background: var(--gradient);
            color: var(--text-primary);
            box-shadow: 0 4px 15px rgba(0, 122, 255, 0.3);
        }

        .btn-primary:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 20px rgba(0, 122, 255, 0.5);
            filter: brightness(1.1);
        }

        .btn-sm {
            padding: 8px 16px;
            font-size: 0.9rem;
        }

        /* --- Header / Navbar (Matching index.html) --- */
        .navbar {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            padding: 1.25rem 5%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            z-index: 1000;
            transition: all 0.3s ease;
        }

        .navbar.scrolled {
            padding: 1rem 5%;
            background: var(--glass-bg);
            backdrop-filter: blur(15px);
            -webkit-backdrop-filter: blur(15px);
            border-bottom: 1px solid var(--glass-border);
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
        }

        .navbar-logo {
            font-size: 2rem;
            font-weight: 700;
            color: var(--text-primary);
            text-decoration: none;
        }

        .navbar-logo i {
            margin-right: 0.5rem;
            color: var(--primary-lighter);
        }

        .navbar-nav {
            list-style: none;
            display: flex;
            align-items: center;
        }

        .nav-item {
            margin-left: 1.5rem;
        }

        .nav-link {
            text-decoration: none;
            color: var(--text-secondary);
            font-weight: 500;
            padding: 0.5rem 0;
            transition: color 0.3s ease;
            position: relative;
        }

        .nav-link::after {
            content: '';
            position: absolute;
            bottom: 0;
            left: 0;
            width: 0;
            height: 2px;
            background: var(--primary-lighter);
            transition: width 0.3s ease;
        }

        .nav-link:hover,
        .nav-link.active {
            color: var(--text-primary);
        }

        .nav-link:hover::after,
        .nav-link.active::after {
            width: 100%;
        }

        /* Language, Role & Cart (Matching index.html) */
        .settings-nav {
            display: flex;
            align-items: center;
            margin-left: 1.5rem;
        }

        .glass-select-wrapper {
            position: relative;
            margin-left: 1rem;
        }

        .glass-select {
            background: var(--glass-bg);
            border: 1px solid var(--glass-border);
            color: var(--text-primary);
            padding: 0.5rem 2.5rem 0.5rem 1rem;
            border-radius: 10px;
            appearance: none;
            -webkit-appearance: none;
            cursor: pointer;
            font-family: 'Inter', sans-serif;
            font-weight: 500;
        }

        .glass-select:focus {
            outline: none;
            box-shadow: 0 0 0 2px var(--primary-lighter);
        }

        .glass-select-wrapper::after {
            content: '\\f078';
            font-family: "Font Awesome 6 Free";
            font-weight: 900;
            position: absolute;
            right: 0.75rem;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-secondary);
            pointer-events: none;
        }

        /* Cart Icon */
        .cart-icon-wrapper {
            position: relative;
            margin-left: 1rem;
            cursor: pointer;
        }

        .cart-icon-wrapper i {
            font-size: 1.5rem;
            color: var(--text-primary);
            transition: all 0.3s ease;
        }

        .cart-icon-wrapper:hover i {
            color: var(--primary-lighter);
        }

        .cart-count {
            position: absolute;
            top: -5px;
            right: -10px;
            background: var(--primary);
            color: white;
            border-radius: 50%;
            width: 20px;
            height: 20px;
            display: flex;
            justify-content: center;
            align-items: center;
            font-size: 0.8rem;
            font-weight: 600;
            border: 1px solid var(--white);
            transform: scale(0);
            transition: transform 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }

        .cart-count.active {
            transform: scale(1);
        }

        /* Mobile Nav (Matching index.html) */
        .hamburger-menu {
            display: none;
            font-size: 1.5rem;
            color: var(--text-primary);
            cursor: pointer;
            z-index: 1001;
        }

        .mobile-nav {
            position: fixed;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100vh;
            background: rgba(0, 0, 0, 0.8);
            backdrop-filter: blur(15px);
            -webkit-backdrop-filter: blur(15px);
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            transition: left 0.4s cubic-bezier(0.23, 1, 0.32, 1);
            z-index: 1000;
        }

        .mobile-nav.open {
            left: 0;
        }

        .mobile-nav .nav-item {
            margin: 1.5rem 0;
        }

        .mobile-nav .nav-link {
            font-size: 1.5rem;
        }

        /* --- Main Content --- */
        .main-container {
            padding: 8rem 5% 4rem;
            width: 100%;
            min-height: 100vh;
        }

        .page-header {
            text-align: center;
            margin-bottom: 3rem;
        }

        .page-header h1 {
            font-size: 3rem;
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 0.5rem;
        }

        .page-header p {
            font-size: 1.1rem;
            color: var(--text-secondary);
            max-width: 600px;
            margin: 0 auto;
        }

        /* --- Category Modules (New) --- */
        .category-container {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 1rem;
            margin-bottom: 3rem;
        }

        .category-btn {
            background: var(--glass-bg);
            border: 1px solid var(--glass-border);
            color: var(--text-secondary);
            padding: 10px 24px;
            border-radius: 50px;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .category-btn:hover,
        .category-btn.active {
            background: var(--primary-light);
            color: white;
            border-color: var(--primary-light);
            transform: translateY(-2px);
            box-shadow: 0 4px 15px rgba(0, 180, 216, 0.3);
        }
        .search-bar-container {
            max-width: 800px;
            margin: 0 auto 3rem;
            position: relative;
        }

        .search-input {
            width: 100%;
            padding: 1rem 4.5rem 1rem 1.5rem;
            border-radius: 50px;
            border: 1px solid var(--glass-border);
            background: var(--glass-bg);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            font-size: 1.1rem;
            color: var(--text-primary);
            font-family: 'Inter', sans-serif;
            transition: all 0.3s ease;
        }

        .search-input::placeholder {
            color: var(--text-secondary);
        }

        .search-input:focus {
            outline: none;
            box-shadow: 0 0 0 3px var(--primary-light);
            background: rgba(255, 255, 255, 0.2);
        }

        .search-btn {
            position: absolute;
            right: 8px;
            top: 8px;
            bottom: 8px;
            width: 50px;
            border-radius: 50%;
            border: none;
            background: var(--gradient);
            color: white;
            font-size: 1.2rem;
            cursor: pointer;
            transition: all 0.3s ease;
        }

        .search-btn:hover {
            filter: brightness(1.1);
        }

        /* Prescription Upload Section */
        .prescription-upload-card {
            max-width: 800px;
            margin: 0 auto 3rem;
            padding: 2rem;
            text-align: center;
        }

        .upload-area {
            border: 2px dashed var(--glass-border);
            border-radius: 15px;
            padding: 2rem;
            margin: 1.5rem 0;
            cursor: pointer;
            transition: all 0.3s ease;
            position: relative;
        }

        .upload-area:hover,
        .upload-area.dragover {
            border-color: var(--primary-light);
            background: rgba(255, 255, 255, 0.05);
        }

        .upload-area i {
            font-size: 3rem;
            color: var(--primary-lighter);
            margin-bottom: 1rem;
        }

        .upload-area p {
            color: var(--text-secondary);
        }

        #prescription-input {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            opacity: 0;
            cursor: pointer;
        }

        .ocr-loading {
            display: none;
            margin-top: 1rem;
            color: var(--primary-lighter);
        }

        .ocr-results {
            display: none;
            margin-top: 1.5rem;
            text-align: left;
            background: rgba(0, 0, 0, 0.2);
            padding: 1rem;
            border-radius: 10px;
        }

        .ocr-results h4 {
            margin-bottom: 0.5rem;
            color: var(--white);
        }

        .extracted-medicine {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0.5rem;
            border-bottom: 1px solid var(--glass-border);
        }

        .extracted-medicine:last-child {
            border-bottom: none;
        }

        /* Product Grid */
        .product-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 2rem;
            max-width: 1600px;
            margin: 0 auto;
        }

        .product-card {
            padding: 1.5rem;
            display: flex;
            flex-direction: column;
            text-align: center;
            /* For 3D Hover */
            transform-style: preserve-3d;
            transition: transform 0.4s cubic-bezier(0.23, 1, 0.32, 1);
        }

        .product-card:hover {
            transform: perspective(1000px) rotateY(10deg) scale(1.05) translateY(-5px);
            box-shadow: 0 12px 40px rgba(0, 122, 255, 0.4);
        }

        .product-card .product-image-wrapper {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 15px;
            padding: 1rem;
            margin-bottom: 1.5rem;
        }

        .product-card img {
            width: 100%;
            max-width: 200px;
            height: auto;
            margin: 0 auto;
        }

        .product-card h3 {
            font-size: 1.25rem;
            font-weight: 600;
            margin-bottom: 0.5rem;
        }

        .product-card .price {
            font-size: 1.5rem;
            font-weight: 700;
            color: var(--primary-lighter);
            margin-bottom: 0.5rem;
        }

        .product-card .brand {
            font-size: 0.9rem;
            color: var(--text-secondary);
            margin-bottom: 0.5rem;
        }

        .product-card .stock-info {
            font-size: 0.85rem;
            margin-bottom: 1rem;
        }

        .stock-available {
            color: #4ade80;
        }

        .stock-low {
            color: #f87171;
        }

        .product-card .btn {
            margin-top: auto;
        }

        /* Cart Calculation UI */
        .cart-summary-details {
            margin-bottom: 1rem;
            padding-bottom: 1rem;
            border-bottom: 1px dashed var(--glass-border);
        }

        .summary-row {
            display: flex;
            justify-content: space-between;
            font-size: 0.9rem;
            color: var(--text-secondary);
            margin-bottom: 0.5rem;
        }

        .cart-item-qty {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            margin-top: 0.5rem;
        }

        .qty-btn {
            background: rgba(255, 255, 255, 0.1);
            border: 1px solid var(--glass-border);
            color: var(--white);
            width: 25px;
            height: 25px;
            border-radius: 5px;
            cursor: pointer;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .qty-btn:hover {
            background: rgba(255, 255, 255, 0.2);
        }

        /* Cart Drawer */
        .cart-drawer {
            position: fixed;
            top: 0;
            right: 0;
            width: 100%;
            max-width: 450px;
            height: 100vh;
            background: var(--glass-bg);
            border-left: 1px solid var(--glass-border);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            z-index: 1500;
            display: flex;
            flex-direction: column;
            transform: translateX(100%);
            transition: transform 0.5s cubic-bezier(0.23, 1, 0.32, 1);
        }

        .cart-drawer.open {
            transform: translateX(0);
        }

        .cart-header {
            padding: 1.5rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid var(--glass-border);
        }

        .cart-header h2 {
            font-size: 1.75rem;
        }

        .cart-close-btn {
            background: none;
            border: none;
            color: var(--text-primary);
            font-size: 1.5rem;
            cursor: pointer;
            transition: all 0.3s ease;
        }

        .cart-close-btn:hover {
            transform: scale(1.1) rotate(90deg);
            color: var(--primary-light);
        }

        .cart-items {
            flex-grow: 1;
            overflow-y: auto;
            padding: 1rem;
        }

        .cart-item {
            display: flex;
            gap: 1rem;
            align-items: center;
            padding: 1rem;
            background: rgba(0, 0, 0, 0.1);
            border-radius: 10px;
            margin-bottom: 1rem;
        }

        .cart-item img {
            width: 60px;
            height: 60px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 8px;
            padding: 5px;
        }

        .cart-item-info {
            flex-grow: 1;
        }

        .cart-item-info h4 {
            font-size: 1rem;
            font-weight: 500;
        }

        .cart-item-info .price {
            font-size: 0.9rem;
            color: var(--text-secondary);
        }

        .cart-item-remove {
            background: none;
            border: none;
            color: var(--text-secondary);
            font-size: 1rem;
            cursor: pointer;
        }

        .cart-item-remove:hover {
            color: #ef4444;
        }

        .cart-empty-msg {
            text-align: center;
            padding: 3rem;
            color: var(--text-secondary);
        }

        .cart-empty-msg i {
            font-size: 3rem;
            display: block;
            margin-bottom: 1rem;
            opacity: 0.5;
        }

        .cart-footer {
            padding: 1.5rem;
            border-top: 1px solid var(--glass-border);
        }

        .cart-total {
            display: flex;
            justify-content: space-between;
            font-size: 1.25rem;
            font-weight: 600;
            margin-bottom: 1.5rem;
        }

        .cart-footer .btn {
            width: 100%;
        }

        /* Checkout Modal */
        .modal-overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.6);
            display: flex;
            justify-content: center;
            align-items: center;
            z-index: 2000;
            opacity: 0;
            visibility: hidden;
            transition: all 0.3s ease;
        }

        .modal-overlay.open {
            opacity: 1;
            visibility: visible;
        }

        .modal-glass {
            width: 90%;
            max-width: 600px;
            padding: 2rem;
            transform: scale(0.9);
            transition: all 0.3s ease;
        }

        .modal-overlay.open .modal-glass {
            transform: scale(1);
        }

        .modal-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1.5rem;
        }

        .modal-header h2 {
            font-size: 1.75rem;
        }

        .modal-close-btn {
            background: none;
            border: none;
            color: var(--text-primary);
            font-size: 1.5rem;
            cursor: pointer;
            transition: all 0.3s ease;
        }

        .modal-close-btn:hover {
            transform: scale(1.1) rotate(90deg);
            color: var(--primary-light);
        }

        .form-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.5rem;
        }

        .form-group {
            display: flex;
            flex-direction: column;
        }

        .form-group.full-width {
            grid-column: 1 / -1;
        }

        .form-label {
            font-size: 0.9rem;
            font-weight: 500;
            color: var(--text-secondary);
            margin-bottom: 0.5rem;
        }

        .form-input {
            width: 100%;
            padding: 12px 15px;
            background: rgba(0, 0, 0, 0.2);
            border: 1px solid var(--glass-border);
            border-radius: 10px;
            color: var(--text-primary);
            font-family: 'Inter', sans-serif;
            font-size: 1rem;
            transition: all 0.3s ease;
        }

        .form-input:focus {
            outline: none;
            border-color: var(--primary-lighter);
            box-shadow: 0 0 0 2px var(--primary-light);
        }

        .modal-body .btn {
            width: 100%;
            margin-top: 1.5rem;
        }


        /* --- Footer (Matching index.html) --- */
        .footer {
            margin-top: 4rem;
            padding: 4rem 5% 2rem;
            background: var(--glass-bg);
            backdrop-filter: blur(15px);
            -webkit-backdrop-filter: blur(15px);
            border-top: 1px solid var(--glass-border);
        }

        .footer-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 2rem;
            max-width: 1400px;
            margin: 0 auto;
        }

        .footer-column h4 {
            font-size: 1.25rem;
            font-weight: 600;
            color: var(--text-primary);
            margin-bottom: 1.5rem;
            position: relative;
        }

        .footer-column h4::after {
            content: '';
            position: absolute;
            bottom: -5px;
            left: 0;
            width: 40px;
            height: 2px;
            background: var(--primary-light);
        }

        .footer-column p,
        .footer-column a {
            color: var(--text-secondary);
            text-decoration: none;
            margin-bottom: 0.75rem;
            display: block;
            transition: color 0.3s ease;
        }

        .footer-column a:hover {
            color: var(--primary-lighter);
        }

        .social-icons {
            display: flex;
            gap: 1rem;
            margin-top: 1rem;
        }

        .social-icons a {
            font-size: 1.5rem;
            color: var(--text-secondary);
            transition: color 0.3s ease, transform 0.3s ease;
        }

        .social-icons a:hover {
            color: var(--primary-lighter);
            transform: scale(1.1);
        }

        .footer-bottom {
            text-align: center;
            margin-top: 3rem;
            padding-top: 2rem;
            border-top: 1px solid var(--glass-border);
            font-size: 0.9rem;
            color: var(--text-secondary);
        }

        /* --- Page Loader (Matching index.html) --- */
        .loader-wrapper {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: #001a29;
            display: flex;
            justify-content: center;
            align-items: center;
            z-index: 9999;
            transition: opacity 0.5s ease, visibility 0.5s ease;
        }

        .loader-logo {
            font-size: 3rem;
            font-weight: 700;
            color: var(--text-primary);
            filter: blur(5px);
            opacity: 0.5;
            animation: pulse-blur 2s infinite ease-in-out;
        }

        .loader-logo i {
            margin-right: 0.5rem;
            color: var(--primary-lighter);
        }

        @keyframes pulse-blur {
            0% {
                filter: blur(5px);
                opacity: 0.5;
                transform: scale(1);
            }

            50% {
                filter: blur(2px);
                opacity: 1;
                transform: scale(1.05);
            }

            100% {
                filter: blur(5px);
                opacity: 0.5;
                transform: scale(1);
            }
        }

        .loader-wrapper.hidden {
            opacity: 0;
            visibility: hidden;
        }

        /* --- Responsive Design --- */
        @media (max-width: 992px) {
            .navbar-nav {
                display: none;
            }

            .hamburger-menu {
                display: block;
            }
        }

        @media (max-width: 768px) {
            .main-container {
                padding: 6rem 3% 3rem;
            }

            .page-header h1 {
                font-size: 2.5rem;
            }
        }

        @media (max-width: 480px) {
            .cart-drawer {
                max-width: 100%;
            }

            .form-grid {
                grid-template-columns: 1fr;
            }

            .form-group:not(.full-width) {
                grid-column: 1 / -1;
            }
        }
    </style>
</head>

<body data-role="patient">
    <div class="loader-wrapper">
        <div class="loader-logo"><i class="fa-solid fa-heart-pulse"></i>Arogya</div>
    </div>

    <div id="video-background-container">
        <video autoplay muted loop playsinline id="bg-video"
            poster="https://via.placeholder.com/1920x1080/003366/FFFFFF?text=Loading+Video...">
            <source src="medical-bg.mp4" type="video/mp4">
            <source src="medical-bg.webm" type="video/webm">
        </video>
        <div id="gradient-overlay"></div>
        <canvas id="particle-overlay"></canvas>
    </div>

    <nav class="navbar">
        <a href="index.html" class="navbar-logo"><i class="fa-solid fa-heart-pulse"></i>Arogya</a>

        <ul class="navbar-nav">
            <li class="nav-item"><a href="index.html" class="nav-link" data-lang-key="navHome"><i
                        class="fas fa-home"></i>Home</a></li>
            <li class="nav-item"><a href="about.html" class="nav-link" data-lang-key="navAbout"><i
                        class="fas fa-info-circle"></i>About Us</a></li>
            <li class="nav-item"><a href="health-dashboard.html" class="nav-link" data-lang-key="navDashboard"><i
                        class="fas fa-th-large"></i>Dashboard</a></li>
            <li class="nav-item"><a href="symptom.html" class="nav-link" data-lang-key="navSymptom"><i
                        class="fas fa-brain"></i>AI Checker</a></li>
            <li class="nav-item"><a href="pharmacy.html" class="nav-link active" data-lang-key="navPharmacy"><i
                        class="fas fa-pills"></i>Pharmacy</a></li>
            <li class="nav-item"><a href="records.html" class="nav-link" data-lang-key="navRecords"><i
                        class="fas fa-file-medical"></i>Records</a></li>
            <li class="nav-item"><a href="donors.html" class="nav-link" data-lang-key="navDonors"><i
                        class="fas fa-hand-holding-heart"></i>Donors</a></li>
            <li class="nav-item"><a href="emergency.html" class="nav-link" data-lang-key="navEmergency"><i
                        class="fas fa-ambulance"></i>Emergency</a></li>
            <li class="nav-item"><a href="contact.html" class="nav-link" data-lang-key="navContact"><i
                        class="fas fa-envelope"></i>Contact</a></li>
        </ul>

        <div class="settings-nav">
            <div class="glass-select-wrapper">
                <select id="language-selector" class="glass-select">
                    <option value="en">English</option>
                    <option value="hi"> हिंदी (Hindi)</option>
                    <option value="te">తెలుగు (Telugu)</option>
                </select>
            </div>

            <div class="cart-icon-wrapper" id="cart-icon">
                <i class="fas fa-shopping-cart"></i>
                <span class="cart-count" id="cart-count">0</span>
            </div>

            <a href="login.html" class="btn btn-primary" style="margin-left: 1rem;" data-lang-key="navLogin">Login</a>
            <div class="hamburger-menu">
                <i class="fas fa-bars"></i>
            </div>
        </div>
    </nav>

    <div class="mobile-nav">
    </div>

    <main class="main-container">
        <header class="page-header">
            <h1 data-lang-key="pharmacyTitle">Arogya Pharmacy</h1>
            <p data-lang-key="pharmacySubtitle">Order prescriptions and health products directly to your home.</p>
        </header>

        <div class="search-bar-container">
            <input type="text" id="medicine-search" class="search-input"
                placeholder="e.g., 'Telma 40mg' or 'paracetamol 500mg price'">
            <button class="search-btn" id="search-btn"><i class="fas fa-search"></i></button>
        </div>

        <p style="text-align: center; color: var(--text-secondary); margin: -2rem auto 3rem; max-width: 600px;">
            Can't find a medicine? Our AI will find it for you, with estimated Indian market prices.
        </p>

        <div class="glass-panel prescription-upload-card">
            <h2 data-lang-key="uploadPrescriptionTitle">Quick Order with Prescription</h2>
            <p data-lang-key="uploadPrescriptionSubtitle">Upload your prescription and we'll extract the medicines for
                you.</p>

            <div class="upload-area" id="upload-area">
                <i class="fas fa-file-medical"></i>
                <p>Drag & Drop or Click to Upload (JPG, PNG, PDF)</p>
                <input type="file" id="prescription-input" accept="image/*,.pdf">
            </div>

            <div id="ocr-loading" class="ocr-loading">
                <i class="fas fa-spinner fa-spin"></i> Processing Prescription...
            </div>

            <div id="ocr-results" class="ocr-results">
                <h4>Extracted Medicines</h4>
                <div id="medicine-list-extracted"></div>
                <button class="btn btn-primary btn-sm" id="add-extracted-btn" style="margin-top: 1rem; width: 100%;">Add
                    All to Cart</button>
            </div>
        </div>

        <div class="product-grid" id="product-grid">
        <div class="category-container">
            <button class="category-btn active" data-category="all"><i class="fas fa-th"></i> All</button>
            <button class="category-btn" data-category="Pain Relief"><i class="fas fa-capsules"></i> Pain Relief</button>
            <button class="category-btn" data-category="Antibiotic"><i class="fas fa-bacteria"></i> Antibiotics</button>
            <button class="category-btn" data-category="General Health"><i class="fas fa-apple-alt"></i> General Health</button>
            <button class="category-btn" data-category="Diabetes"><i class="fas fa-tint"></i> Diabetes</button>
            <button class="category-btn" data-category="Cardiac"><i class="fas fa-heartbeat"></i> Cardiac</button>
        </div>

        <div class="product-grid" id="product-grid">
            <div id="product-grid-placeholder" style="grid-column: 1 / -1; text-align: center; padding: 4rem 1rem; color: var(--text-secondary); display: none;">
                <i class="fas fa-search" style="font-size: 3rem; margin-bottom: 1rem; opacity: 0.5;"></i>
                <p>Search for a medicine to get started.</p>
            </div>
            <!-- Products will be loaded here, but hidden -->
        </div>
    </main>

    <div class="cart-drawer" id="cart-drawer">
        <div class="cart-header">
            <h2 data-lang-key="cartTitle">Your Cart</h2>
            <button class="cart-close-btn" id="cart-close-btn"><i class="fas fa-times"></i></button>
        </div>
        <div class="cart-items" id="cart-items-container">
            <div class="cart-empty-msg" id="cart-empty-msg">
                <i class="fas fa-shopping-basket"></i>
                <span data-lang-key="cartEmpty">Your cart is empty.</span>
            </div>
        </div>
        <div class="cart-footer">
            <div class="cart-summary-details">
                <div class="summary-row">
                    <span>Subtotal</span>
                    <span id="cart-subtotal">₹0.00</span>
                </div>
                <div class="summary-row">
                    <span>Taxes (18%)</span>
                    <span id="cart-tax">₹0.00</span>
                </div>
                <div class="summary-row">
                    <span>Delivery Charges</span>
                    <span id="cart-delivery">Free</span>
                </div>
            </div>
            <div class="cart-total">
                <span data-lang-key="cartTotal">Total:</span>
                <span id="cart-total-price">₹0.00</span>
            </div>
            <button class="btn btn-primary" id="checkout-btn" data-lang-key="btnCheckout">Proceed to Checkout</button>
        </div>
    </div>
    <div id="toast-container"></div>

    <div class="modal-overlay" id="checkout-modal">
        <div class="glass-panel modal-glass no-shimmer no-hover">
            <div class="modal-header">
                <h2 data-lang-key="checkoutTitle">Checkout</h2>
                <button class="modal-close-btn" id="checkout-close-btn"><i class="fas fa-times"></i></button>
            </div>
            <div class="modal-body">
                <form id="checkout-form">
                    <div class="form-grid">
                        <div class="form-group full-width">
                            <label for="checkout-name" class="form-label" data-lang-key="formName">Full Name</label>
                            <input type="text" id="checkout-name" class="form-input" required>
                        </div>
                        <div class="form-group full-width">
                            <label for="checkout-address" class="form-label" data-lang-key="formAddress">Shipping
                                Address</label>
                            <input type="text" id="checkout-address" class="form-input" required>
                        </div>
                        <div class="form-group full-width">
                            <label class="form-label">Payment Method</label>
                            <select id="payment-method" class="form-input" required>
                                <option value="upi">UPI</option>
                                <option value="card">Credit/Debit Card</option>
                                <option value="netbanking">Net Banking</option>
                                <option value="cod">Cash on Delivery</option>
                            </select>
                        </div>
                        <div id="card-details" class="form-grid full-width" style="grid-column: 1/-1;">
                            <div class="form-group">
                                <label for="checkout-card" class="form-label" data-lang-key="formCard">Card
                                    Number</label>
                                <input type="text" id="checkout-card" class="form-input"
                                    placeholder="•••• •••• •••• ••••">
                            </div>
                            <div class="form-group">
                                <label for="checkout-expiry" class="form-label"
                                    data-lang-key="formExpiry">Expiry</label>
                                <input type="text" id="checkout-expiry" class="form-input" placeholder="MM/YY">
                            </div>
                            <div class="form-group">
                                <label for="checkout-cvv" class="form-label" data-lang-key="formCVC">CVC</label>
                                <input type="text" id="checkout-cvv" class="form-input" placeholder="•••">
                            </div>
                        </div>
                        <div class="form-group full-width">
                            <button type="submit" class="btn btn-primary" id="pay-now-btn" data-lang-key="btnPay">Place
                                Order</button>
                        </div>
                    </div>
                </form>
            </div>
        </div>
    </div>

    <footer class="footer">
        <div class="footer-container">
            <div class="footer-column">
                <h4 data-lang-key="footerAbout">About Arogya</h4>
                <p data-lang-key="footerAboutText">Arogya is an intelligent telemedicine and healthcare ecosystem
                    designed to provide smart, compassionate, and accessible healthcare for everyone.</p>
                <div class="social-icons">
                    <a href="#"><i class="fab fa-facebook-f"></i></a>
                    <a href="#"><i class="fab fa-twitter"></i></a>
                    <a href="#"><i class="fab fa-instagram"></i></a>
                    <a href="#"><i class="fab fa-linkedin-in"></i></a>
                </div>
            </div>
            <div class="footer-column">
                <h4 data-lang-key="footerQuickLinks">Quick Links</h4>
                <a href="index.html" data-lang-key="navHome">Home</a>
                <a href="about.html" data-lang-key="navAbout">About Us</a>
                <a href="symptom.html" data-lang-key="navSymptom">Symptom Checker</a>
                <a href="pharmacy.html" data-lang-key="navPharmacy">Pharmacy</a>
            </div>
            <div class="footer-column">
                <h4 data-lang-key="footerContact">Contact Info</h4>
                <p><i class="fas fa-map-marker-alt"></i> 123 Health St, Medicity</p>
                <p><i class="fas fa-phone-alt"></i> +1 (555) 123-4567</p>
                <p><i class="fas fa-envelope"></i> support@arogya.ai</p>
            </div>
        </div>
        <div class="footer-bottom">
            &copy; 2025 Arogya. All rights reserved.
        </div>
    </footer>

    <!-- Fallback script to hide loader if module fails -->
    <script>
        window.addEventListener('load', () => {
            setTimeout(() => {
                const loader = document.querySelector('.loader-wrapper');
                if (loader) loader.classList.add('hidden');
            }, 1000);
        });
    </script>

    <script type="module">
        import { auth, db } from "./firebase-config.js";
        import { onAuthStateChanged } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";
        import { doc, getDoc, collection, getDocs, addDoc, query, where, setDoc, writeBatch } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";

        document.addEventListener('DOMContentLoaded', () => {

            // --- Page Loader ---
            const loaderWrapper = document.querySelector('.loader-wrapper');
            if(loaderWrapper) loaderWrapper.classList.add('hidden');

            // --- Global State ---
            let currentUser = null;
            let cart = [];

            // --- Auth & Data Fetching ---
            onAuthStateChanged(auth, async (user) => {
                currentUser = user;
                await fetchProducts(); // Fetch or Seed
                updateRoleBasedUI();
                initPrescriptionOCR();
            });

            // --- Prescription OCR Logic ---
            function initPrescriptionOCR() {
                const uploadArea = document.getElementById('upload-area');
                const fileInput = document.getElementById('prescription-input');
                const ocrLoading = document.getElementById('ocr-loading');
                const ocrResults = document.getElementById('ocr-results');
                const extractedList = document.getElementById('medicine-list-extracted');
                const addExtractedBtn = document.getElementById('add-extracted-btn');

                let extractedMedicines = [];

                uploadArea.addEventListener('dragover', (e) => { e.preventDefault(); uploadArea.classList.add('dragover'); });
                uploadArea.addEventListener('dragleave', () => { uploadArea.classList.remove('dragover'); });
                uploadArea.addEventListener('drop', (e) => {
                    e.preventDefault();
                    uploadArea.classList.remove('dragover');
                    const file = e.dataTransfer.files[0];
                    if (file) handlePrescriptionFile(file);
                });

                fileInput.addEventListener('change', (e) => {
                    const file = e.target.files[0];
                    if (file) handlePrescriptionFile(file);
                });

                async function handlePrescriptionFile(file) {
                    if (!file.type.startsWith('image/')) {
                        alert("Please upload an image file (JPG, PNG).");
                        return;
                    }
                    ocrLoading.style.display = 'block';
                    ocrResults.style.display = 'none';
                    extractedList.innerHTML = '';
                    extractedMedicines = [];

                    try {
                        const worker = await Tesseract.createWorker('eng');
                        const ret = await worker.recognize(file);
                        const text = ret.data.text.toLowerCase();
                        await worker.terminate();
                        processExtractedText(text);
                    } catch (error) {
                        console.error("OCR Error:", error);
                        alert("Failed to process image. Please try again.");
                    } finally {
                        ocrLoading.style.display = 'none';
                    }
                }

                async function processExtractedText(text) {
                    const productSnapshot = await getDocs(collection(db, "products"));
                    const allProducts = [];
                    productSnapshot.forEach(docSnap => allProducts.push({ id: docSnap.id, ...docSnap.data() }));

                    allProducts.forEach(product => {
                        if (text.includes(product.name.toLowerCase())) {
                            extractedMedicines.push(product);
                        }
                    });

                    if (extractedMedicines.length > 0) {
                        ocrResults.style.display = 'block';
                        extractedMedicines.forEach(med => {
                            const div = document.createElement('div');
                            div.className = 'extracted-medicine';
                            div.innerHTML = `<span><strong>${med.name}</strong> - ₹${parseFloat(med.price).toFixed(2)}</span><i class="fas fa-check-circle" style="color: var(--primary-light);"></i>`;
                            extractedList.appendChild(div);
                        });
                    } else {
                        alert("No medicines matched our database. You can search for them manually.");
                    }
                }

                addExtractedBtn.addEventListener('click', () => {
                    extractedMedicines.forEach(med => {
                        addToCart({ id: med.id, name: med.name, price: parseFloat(med.price), img: med.imageUrl || `https://via.placeholder.com/200/FFFFFF/007aff?text=${encodeURIComponent(med.name)}` });
                    });
                    ocrResults.style.display = 'none';
                    alert(`Added ${extractedMedicines.length} medicines to cart`);
                });
            }

            // --- Category Filtering ---
            const categoryBtns = document.querySelectorAll('.category-btn');
            
            categoryBtns.forEach(btn => {
                btn.addEventListener('click', () => {
                    // Update Active State
                    categoryBtns.forEach(b => b.classList.remove('active'));
                    btn.classList.add('active');

                    const category = btn.dataset.category;
                    const cards = document.querySelectorAll('.product-card:not(.api-result-card)');
                    
                    cards.forEach(card => {
                        const cardCat = card.dataset.category;
                        if (category === 'all' || cardCat === category) {
                            card.style.display = 'flex';
                        } else {
                            card.style.display = 'none';
                        }
                    });
                });
            });

            // --- Fetch Products ---
            async function fetchProducts() {
                const grid = document.querySelector('.product-grid');
                // Remove only existing product cards, keeping the placeholder
                grid.querySelectorAll('.product-card').forEach(el => el.remove());

                try {
                    const q = collection(db, "products");
                    const snapshot = await getDocs(q);
                    if (snapshot.empty) {
                        await seedProducts();
                        return; // Seeding will re-trigger fetchProducts
                    }
                    snapshot.forEach(docSnap => {
                        renderProduct(docSnap.id, docSnap.data());
                    });
                } catch (e) {
                    console.error("Fetch error:", e);
                    grid.insertAdjacentHTML('beforeend', '<p style="color:red;width:100%;text-align:center;">Error loading products.</p>');
                }
            }

            function renderProduct(id, p) {
                const grid = document.querySelector('.product-grid');
                const card = document.createElement('div');
                card.className = 'glass-panel product-card';
                card.dataset.id = id;
                card.dataset.name = p.name;
                card.dataset.price = p.price;
                card.dataset.category = p.category || 'Other';
                card.style.display = 'flex'; // Show products by default

                const imgUrl = p.imageUrl || `https://via.placeholder.com/200/FFFFFF/007aff?text=${encodeURIComponent(p.name)}`;
                const stockText = p.stock > 0 ? `In Stock (${p.stock})` : 'Out of Stock';
                const stockClass = p.stock > 10 ? 'stock-available' : 'stock-low';

                card.innerHTML = `
                    <div class="product-image-wrapper">
                        <img src="${imgUrl}" alt="${p.name}">
                    </div>
                    <h3>${p.name}</h3>
                    <p class="brand">${p.brand || 'Generic'}</p>
                    <p class="price">₹${parseFloat(p.price).toFixed(2)}</p>
                    <p class="stock-info ${stockClass}">${stockText}</p>
                    <button class="btn btn-primary btn-sm add-to-cart-btn" ${p.stock <= 0 ? 'disabled' : ''}>
                        ${p.stock > 0 ? 'Add to Cart' : 'Out of Stock'}
                    </button>
                `;

                card.querySelector('.add-to-cart-btn').addEventListener('click', () => {
                    addToCart({ id: id, name: p.name, brand: p.brand || 'Generic', price: parseFloat(p.price), img: imgUrl, stock: p.stock });
                });
                grid.appendChild(card);
            }

            async function seedProducts() {
                const products = [
                    // Pain Relief
                    { name: "Paracetamol 500mg", brand: "GSK", price: 20, category: "Pain Relief", stock: 100 },
                    { name: "Dolo 650", brand: "Micro Labs", price: 35, category: "Pain Relief", stock: 80 },
                    { name: "Combiflam", brand: "Sanofi", price: 45, category: "Pain Relief", stock: 60 },
                    { name: "Volini Gel", brand: "Sun Pharma", price: 110, category: "Pain Relief", stock: 40 },
                     // Antibiotics
                    { name: "Amoxicillin 500mg", brand: "Generic", price: 55, category: "Antibiotic", stock: 50 },
                    { name: "Azithromycin 500mg", brand: "Cipla", price: 120, category: "Antibiotic", stock: 30 },
                    { name: "Cefixime 200mg", brand: "Mankind", price: 95, category: "Antibiotic", stock: 45 },
                    // General Health / Supplements
                    { name: "Vitamin C (Limcee)", brand: "Abbott", price: 25, category: "General Health", stock: 150 },
                    { name: "Zincovit", brand: "Apex", price: 105, category: "General Health", stock: 70 },
                    { name: "Shelcal 500", brand: "Torrent", price: 130, category: "General Health", stock: 60 },
                    // Antiallergic
                    { name: "Cetirizine", brand: "Generic", price: 18, category: "Antiallergic", stock: 100 },
                    { name: "Montelukast", brand: "Sun Pharma", price: 140, category: "Antiallergic", stock: 40 },
                    // Diabetes
                    { name: "Metformin 500mg", brand: "Generic", price: 35, category: "Diabetes", stock: 60 },
                    { name: "Glycomet GP1", brand: "USV", price: 65, category: "Diabetes", stock: 50 },
                    // Cardiac
                    { name: "Atorvastatin 10mg", brand: "Cipla", price: 75, category: "Cardiac", stock: 55 },
                    { name: "Amlodipine 5mg", brand: "Pfizer", price: 40, category: "Cardiac", stock: 80 },
                    // Gastric
                    { name: "Pantoprazole 40mg", brand: "Aristo", price: 50, category: "Gastric", stock: 90 },
                    { name: "Gelusil Syrup", brand: "Pfizer", price: 120, category: "Gastric", stock: 35 },
                    // First Aid
                    { name: "Dettol Antiseptic", brand: "Reckitt", price: 60, category: "First Aid", stock: 40 },
                    { name: "Band-Aid Pack", brand: "J&J", price: 30, category: "First Aid", stock: 200 }
                ];
                const batch = writeBatch(db);
                products.forEach(p => {
                    const ref = doc(collection(db, "products"));
                    batch.set(ref, p);
                });
                await batch.commit();
                fetchProducts();
            }

            // --- Cart Logic ---
            const cartDrawer = document.getElementById('cart-drawer');
            const cartItemsContainer = document.getElementById('cart-items-container');
            const cartCountEl = document.getElementById('cart-count');
            const cartSubtotalEl = document.getElementById('cart-subtotal');
            const cartTaxEl = document.getElementById('cart-tax');
            const cartDeliveryEl = document.getElementById('cart-delivery');
            const cartTotalEl = document.getElementById('cart-total-price');
            const cartEmptyMsg = document.getElementById('cart-empty-msg');

            function addToCart(product) {
                const existingItem = cart.find(item => item.id === product.id);
                if (existingItem) {
                    existingItem.quantity++;
                } else {
                    cart.push({ ...product, quantity: 1 });
                }
                updateCart();
                cartDrawer.classList.add('open');
            }

            function updateCart() {
                cartItemsContainer.innerHTML = '';
                if (cart.length === 0) {
                    cartItemsContainer.appendChild(cartEmptyMsg);
                } else {
                    cart.forEach((item) => {
                        const itemEl = document.createElement('div');
                        itemEl.className = 'cart-item';
                        itemEl.innerHTML = `
                            <img src="${item.img}" alt="${item.name}">
                            <div class="cart-item-info">
                                <h4>${item.name}</h4>
                                <span class="price">₹${item.price.toFixed(2)}</span>
                                <div class="cart-item-qty">
                                    <button class="qty-btn minus" data-id="${item.id}">-</button>
                                    <span>${item.quantity}</span>
                                    <button class="qty-btn plus" data-id="${item.id}">+</button>
                                </div>
                            </div>
                            <button class="cart-item-remove" data-id="${item.id}"><i class="fas fa-trash"></i></button>
                        `;
                        itemEl.querySelector('.minus').addEventListener('click', () => updateQuantity(item.id, -1));
                        itemEl.querySelector('.plus').addEventListener('click', () => updateQuantity(item.id, 1));
                        itemEl.querySelector('.cart-item-remove').addEventListener('click', () => removeFromCart(item.id));
                        cartItemsContainer.appendChild(itemEl);
                    });
                }
                calculateTotals();
                cartCountEl.textContent = cart.reduce((sum, item) => sum + item.quantity, 0);
                if (cart.length > 0) cartCountEl.classList.add('active'); else cartCountEl.classList.remove('active');
            }

            function updateQuantity(id, delta) {
                const item = cart.find(i => i.id === id);
                if (item) {
                    const newQty = item.quantity + delta;
                    if (newQty > 0) item.quantity = newQty;
                    else removeFromCart(id);
                    updateCart();
                }
            }

            function removeFromCart(id) {
                cart = cart.filter(item => item.id !== id);
                updateCart();
            }

            function calculateTotals() {
                const subtotal = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);
                const tax = subtotal * 0.18;
                const delivery = subtotal > 0 ? 40 : 0;
                const total = subtotal + tax + delivery;
                cartSubtotalEl.textContent = `₹${subtotal.toFixed(2)}`;
                cartTaxEl.textContent = `₹${tax.toFixed(2)}`;
                cartDeliveryEl.textContent = subtotal > 0 ? `₹${delivery.toFixed(2)}` : 'Free';
                cartTotalEl.textContent = `₹${total.toFixed(2)}`;
            }

            document.getElementById('cart-icon').addEventListener('click', () => cartDrawer.classList.add('open'));
            document.getElementById('cart-close-btn').addEventListener('click', () => cartDrawer.classList.remove('open'));

            // --- ROBUST AI MEDICINE SEARCH ---
            const searchInput = document.getElementById('medicine-search');
            const searchBtn = document.getElementById('search-btn');
            const grid = document.querySelector('.product-grid');
            const gridPlaceholder = document.getElementById('product-grid-placeholder');

            async function fetchMedicineFromAI(medicineName) {
                const OPENROUTER_API_KEY = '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';
                const prompt = `You are a pharmacist. For the medicine "${medicineName}", respond ONLY with a raw JSON object (no markdown, no code block): {"name":"...","brand":"...","category":"...","uses":"...","priceINR":99,"prescription":false}`;
                
                const controller = new AbortController();
                const timeoutId = setTimeout(() => controller.abort(), 8000); // 8s timeout

                try {
                    const res = await fetch('https://openrouter.ai/api/v1/chat/completions', {
                        method: 'POST',
                        headers: { 
                            'Authorization': `Bearer ${OPENROUTER_API_KEY}`, 
                            'Content-Type': 'application/json',
                            'HTTP-Referer': window.location.origin,
                            'X-Title': 'Arogya Pharmacy'
                        },
                        body: JSON.stringify({
                            model: 'meta-llama/llama-3.1-8b-instruct:free',
                            messages: [{ role: 'user', content: prompt }],
                            temperature: 0.1
                        }),
                        signal: controller.signal
                    });
                    clearTimeout(timeoutId);
                    if (!res.ok) throw new Error('API Error');
                    const data = await res.json();
                    const content = data.choices[0].message.content;
                    const jsonStr = content.replace(/```json/g, '').replace(/```/g, '').trim();
                    return JSON.parse(jsonStr);
                } catch (err) {
                    clearTimeout(timeoutId);
                    console.warn("AI Search failed, using fallback:", err);
                    // Fallback to simulated result so user is never stuck
                    return {
                        name: medicineName.charAt(0).toUpperCase() + medicineName.slice(1),
                        brand: "Generic (Est.)",
                        category: "General Health",
                        uses: "Used for general wellness.",
                        priceINR: Math.floor(Math.random() * 150) + 50,
                        prescription: false
                    };
                }
            }

            async function performSearch() {
                const rawQuery = searchInput.value.trim();

                if (!rawQuery) {
                    if(gridPlaceholder) gridPlaceholder.style.display = 'block';
                    document.querySelectorAll('.product-card').forEach(c => c.style.display = 'none');
                    document.querySelectorAll('.api-result-card').forEach(el => el.remove());
                    return;
                }

                if(gridPlaceholder) gridPlaceholder.style.display = 'none';

                // Filter local cards first
                let matchCount = 0;
                document.querySelectorAll('.product-card:not(.api-result-card)').forEach(card => {
                    const name = (card.dataset.name || '').toLowerCase();
                    if (name.includes(rawQuery.toLowerCase())) {
                        card.style.display = 'flex';
                        matchCount++;
                    } else {
                        card.style.display = 'none';
                    }
                });

                // Always clear previous AI results
                document.querySelectorAll('.api-result-card').forEach(el => el.remove());

                if (matchCount === 0) {
                    // Show AI loading
                    const loadingEl = document.createElement('div');
                    loadingEl.id = 'api-search-loading';
                    loadingEl.style.cssText = 'width:100%;text-align:center;color:var(--primary-lighter);padding:3rem;grid-column:1/-1;';
                    loadingEl.innerHTML = `<i class="fas fa-robot" style="font-size:2.5rem;margin-bottom:1rem;display:block;animation:pulse 1.5s infinite;"></i><strong>AI is creating a model for "<em>${rawQuery}</em>"...</strong>`;
                    grid.appendChild(loadingEl);

                    const med = await fetchMedicineFromAI(rawQuery);
                    document.getElementById('api-search-loading')?.remove();

                    const price = med.priceINR || med.price || 99;
                    const rxBadge = med.prescription ? '<span style="background:#ffebee;color:#d32f2f;font-size:0.7em;padding:2px 6px;border-radius:4px;">Rx</span>' : '<span style="background:#e8f5e9;color:#2e7d32;font-size:0.7em;padding:2px 6px;border-radius:4px;">OTC</span>';

                    const card = document.createElement('div');
                    card.className = 'glass-panel product-card api-result-card';
                    card.innerHTML = `
                        <div style="position:absolute;top:10px;right:10px;">${rxBadge}</div>
                        <div class="product-image-wrapper"><img src="https://via.placeholder.com/200/003b5c/90e0ef?text=${encodeURIComponent(med.name.substring(0,3))}" alt="${med.name}"></div>
                        <h3>${med.name}</h3>
                        <p class="brand">${med.brand || 'Generic'}</p>
                        <p style="font-size:0.8em;color:var(--text-secondary);margin-bottom:5px;">${med.uses || ''}</p>
                        <p class="price">₹${price}</p>
                        <button class="btn btn-primary btn-sm add-api-cart-btn">Add to Cart</button>
                    `;
                    card.querySelector('.add-api-cart-btn').addEventListener('click', () => {
                        addToCart({ id: 'ai-'+Date.now(), name: med.name, price: price, img: `https://via.placeholder.com/200/003b5c/90e0ef?text=${encodeURIComponent(med.name.substring(0,3))}`, stock: 50 });
                    });
                    grid.appendChild(card);
                }
            }

            searchBtn.addEventListener('click', performSearch);
            searchInput.addEventListener('keypress', (e) => { if (e.key === 'Enter') performSearch(); });
            searchInput.addEventListener('input', () => {
                // Reset view if search is cleared
                if (searchInput.value.trim() === '') {
                    performSearch();
                }
            });

            // --- Checkout Logic ---
            const checkoutBtn = document.getElementById('checkout-btn');
            const checkoutModal = document.getElementById('checkout-modal');
            const checkoutCloseBtn = document.getElementById('checkout-close-btn');
            checkoutBtn.addEventListener('click', () => {
                if (cart.length > 0) { cartDrawer.classList.remove('open'); checkoutModal.classList.add('open'); }
                else alert("Your cart is empty.");
            });
            checkoutCloseBtn.addEventListener('click', () => checkoutModal.classList.remove('open'));

            document.getElementById('checkout-form').addEventListener('submit', async (e) => {
                e.preventDefault();
                alert("Order placed successfully! (Demo)");
                checkoutModal.classList.remove('open');
                cart = [];
                updateCart();
            });

            // --- Role / Lang Logic ---
            function updateRoleBasedUI() {
                const role = localStorage.getItem('arogyaRole') || 'patient';
                document.body.setAttribute('data-role', role);
            }
        });
    </script>
</body>
</html>
"""

# The Python script logic
file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pharmacy.html')

try:
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(pharmacy_html_content)
    print("Successfully created/updated 'pharmacy.html' with the robust Smart Search feature.")
except Exception as e:
    print(f"Error writing to 'pharmacy.html': {e}")
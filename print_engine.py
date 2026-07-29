import weasyprint

def generate_hebrew_menu_pdf():
    html_content = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>רומיאו קפה - תפריט להדפסה</title>
    <style>
        @page {
            size: A4 portrait;
            margin: 10mm 12mm;
            @bottom-center {
                content: "כשר למהדרין בהשגחת הרבנות תל אביב • דיזנגוף סנטר";
                font-family: 'Rubik', sans-serif;
                font-size: 8pt;
                color: #5C1D24;
            }
        }

        * { box-sizing: border-box; margin: 0; padding: 0; }

        body {
            font-family: 'Rubik', Arial, sans-serif;
            color: #2B2927;
            background-color: #FFFFFF;
            line-height: 1.35;
            font-size: 9.5pt;
        }

        .header {
            text-align: center;
            padding-bottom: 12px;
            margin-bottom: 16px;
            border-bottom: 2px solid #D4AF37;
        }

        .header h1 {
            font-size: 26pt;
            font-weight: 700;
            color: #5C1D24;
            letter-spacing: 1px;
        }

        .header .subtitle {
            font-size: 10pt;
            color: #C85A32;
            font-weight: 500;
        }

        .columns-layout {
            display: table;
            width: 100%;
            table-layout: fixed;
        }

        .column {
            display: table-cell;
            width: 48.5%;
            vertical-align: top;
        }

        .column-gap {
            display: table-cell;
            width: 3%;
        }

        .category-block {
            margin-bottom: 16px;
            page-break-inside: avoid;
        }

        .category-title {
            font-size: 13pt;
            font-weight: 700;
            color: #5C1D24;
            border-bottom: 1.5px solid #C85A32;
            padding-bottom: 3px;
            margin-bottom: 8px;
        }

        .menu-item {
            margin-bottom: 8px;
            padding-bottom: 6px;
            border-bottom: 1px dashed #EAE6DF;
        }

        .item-header {
            display: table;
            width: 100%;
        }

        .item-name {
            display: table-cell;
            font-size: 10.5pt;
            font-weight: 700;
            color: #2B2927;
            text-align: right;
        }

        .item-price {
            display: table-cell;
            text-align: left;
            font-size: 10.5pt;
            font-weight: 700;
            color: #C85A32;
            white-space: nowrap;
        }

        .item-desc {
            font-size: 8.5pt;
            color: #555555;
            margin-top: 2px;
        }

        .addons {
            margin-top: 3px;
            font-size: 8pt;
            color: #5C1D24;
            background: #FAF8F5;
            padding: 4px;
            border-radius: 4px;
        }
    </style>
</head>
<body>

    <div class="header">
        <h1>רומיאו קפה • ROMEO CAFÉ</h1>
        <div class="subtitle">תפריט ארוחות בוקר, כריכים, סלטים ופסטות • דיזנגוף סנטר</div>
    </div>

    <div class="columns-layout">
        <div class="column">
            <div class="category-block">
                <div class="category-title">ארוחות בוקר</div>
                
                <div class="menu-item">
                    <div class="item-header">
                        <span class="item-name">בוקר רומיאו</span>
                        <span class="item-price">79 ₪</span>
                    </div>
                    <div class="item-desc">ביצה לבחירה (חביתה/עין/עין הפוכה/מקושקשת), אבוקדו וסלט ירקות גינה. מוגש עם סלט ביצים, סלט טונה, שמנת, פטה, חמאה, לחם הבית ומאפה אישי. כולל מיץ סחוט וקפה.</div>
                    <div class="addons">תוספות: בצל מקורמל / עשבי תיבול / גאודה +5 ₪ | סלמון מעושן +13 ₪</div>
                </div>

                <div class="menu-item">
                    <div class="item-header">
                        <span class="item-name">השקשוקה הלוהטת של רומיאו</span>
                        <span class="item-price">63 ₪</span>
                    </div>
                    <div class="item-desc">מוגש עם חלילה, לחם הבית, סלט ירקות גינה וטחינה.</div>
                </div>

                <div class="menu-item">
                    <div class="item-header">
                        <span class="item-name">קערת מוזלי</span>
                        <span class="item-price">45 ₪</span>
                    </div>
                    <div class="item-desc">יוגורט בקר, גרנולה, פירות העונה, אוכמניות ודבש.</div>
                </div>
            </div>

            <div class="category-block">
                <div class="category-title">כריכים</div>
                <div class="menu-item">
                    <div class="item-header">
                        <span class="item-name">כריך חביתת ירק בחלה</span>
                        <span class="item-price">25 ₪</span>
                    </div>
                </div>
                <div class="menu-item">
                    <div class="item-header">
                        <span class="item-name">בייגל סלמון מעושן ושמנת</span>
                        <span class="item-price">35 ₪</span>
                    </div>
                </div>
            </div>
        </div>

        <div class="column-gap"></div>

        <div class="column">
            <div class="category-block">
                <div class="category-title">סלטים</div>
                <div class="menu-item">
                    <div class="item-header">
                        <span class="item-name">סלט יווני</span>
                        <span class="item-price">49 ₪</span>
                    </div>
                    <div class="item-desc">עגבניות, שרי, בצל סגול, מלפפון, זיתי קלמטה וקוביות בולגרית.</div>
                </div>
                <div class="menu-item">
                    <div class="item-header">
                        <span class="item-name">סלט קיסר</span>
                        <span class="item-price">56 ₪</span>
                    </div>
                </div>
            </div>

            <div class="category-block">
                <div class="category-title">פסטות</div>
                <div class="menu-item">
                    <div class="item-header">
                        <span class="item-name">פנה שמנת פטריות וכמהין</span>
                        <span class="item-price">61 ₪</span>
                    </div>
                    <div class="item-desc">פטריות פורטובלו, מחית כמהין, שמנת וטימין.</div>
                </div>
                <div class="menu-item">
                    <div class="item-header">
                        <span class="item-name">פנה ארביאטה מוצרלה</span>
                        <span class="item-price">60 ₪</span>
                    </div>
                </div>
            </div>
        </div>
    </div>

</body>
</html>"""

    with open("cafe_romeo_hebrew_print.html", "w", encoding="utf-8") as f:
        f.write(html_content)

    weasyprint.HTML("cafe_romeo_hebrew_print.html").write_pdf("cafe_romeo_hebrew_print.pdf")

if __name__ == "__main__":
    generate_hebrew_menu_pdf()
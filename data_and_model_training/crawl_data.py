print("--- He thong bat dau khoi dong... ---") 
from DrissionPage import ChromiumPage, ChromiumOptions
import pandas as pd
import random 
import time
from datetime import datetime
from functools import reduce

def smooth_scroll(page):
    """Cuộn trang an toàn, xử lý trường hợp trang tự refresh."""
    try:
        time.sleep(2)  # chờ trang ổn định trước khi thao tác
        total_height = page.run_js('return document.body.scrollHeight')
        current_pos = 0

        while current_pos < total_height:
            step = random.randint(300, 600)
            current_pos += step

            try:
                page.run_js(f'window.scrollTo(0, {current_pos});')
            except Exception:
                print("⚠️ Trang đang refresh, chờ tải lại...")
                time.sleep(5)
                continue

            time.sleep(random.uniform(0.4, 0.9))

            try:
                total_height = page.run_js('return document.body.scrollHeight')
            except Exception:
                print("⚠️ Không lấy được chiều cao trang, thử lại...")
                time.sleep(5)
                break

    except Exception as e:
        print(f"⚠️ Lỗi khi cuộn trang: {e}")
        time.sleep(5)

def extract_shopee_home_appliances():
    print(">>> Da vao duoc ben trong ham extract!") # Them dong nay de test
    # # Khởi tạo Options
    # co = ChromiumOptions()  # BẮT BUỘC: Vì Docker CLI làm gì có màn hình để hiển thị
    # co.set_argument('--no-sandbox')     # BẮT BUỘC: Bỏ qua chế độ hộp cát bảo mật của Linux
    # co.set_argument('--disable-gpu')    # Tắt tăng tốc phần cứng đồ họa của Chrome
    # co.set_user_data_path('/app/ShopeeProfile')
    # # co.set_user_data_path(r'D:/ShopeeProfile') 
    
    page = ChromiumPage()
    api_url = "api/v4/search/search_items"
    
    # CẬP NHẬT: Thêm sortBy=sales để cố định danh sách theo sản phẩm bán chạy (ổn định hơn)
    categories = {
        "Women_Fashion" : "https://shopee.vn/search?keyword=qu%E1%BA%A7n%20%C3%A1o%20n%E1%BB%AF&sortBy=sales"
    }
    
    all_data = []
    now = datetime.now()
    timestamp_str = now.strftime("%Y%m%d_%H%M")
    
    try:
        print(f"--- Bắt đầu phiên cào: {now.strftime('%d/%m/%Y %H:%M:%S')} ---")
        for group_name, base_url in categories.items():
            # CẬP NHẬT: Tăng range từ 1 lên 6 trang để lấy tập mẫu lớn hơn, tăng khả năng giao thoa
            for page_num in range(5): 
                target_url = f"{base_url}&page={page_num}"
                
                page.listen.start(api_url)
                page.get(target_url)
                
                # Giữ nguyên phần dừng để đăng nhập ở trang đầu tiên
                if page_num == 0:
                    print(f"🚀 Đã tải trang {page_num}. Nếu thấy màn hình chặn, hãy đăng nhập hoặc giải CAPTCHA.")
                    input("⏳ Dừng lại để đăng nhập... Sau khi hoàn tất, nhấn Enter...")

                print(f"   📥 Đang cuộn trang (Page {page_num})...")
                smooth_scroll(page)
                
                res = page.listen.wait(timeout=15)
                
                if not res or not res.response.body:
                    print(f"   ⚠️ Phát hiện dấu hiệu bị chặn!")
                    input("Nhấn Enter sau khi đã xử lý xong trên trình duyệt...")
                    page.get(target_url)
                    smooth_scroll(page)
                    res = page.listen.wait(timeout=15)

                if res and res.response and res.response.body:
                    body = res.response.body
                    if body.get('error') is not None:
                        continue

                    items = body.get('items', [])
                    if not items:
                        continue

                    for i in items:
                        try:
                            b = i.get('item_basic') if i.get('item_basic') else i
                            # CẬP NHẬT: Loại bỏ các item là quảng cáo (ads) để dữ liệu thuần khiết và dễ trùng khớp hơn
                            if b.get('itemid') and not i.get('adsid'):
                                rating_info = b.get('item_rating', {})
                                r_count_list = rating_info.get('rating_count', [0, 0, 0, 0, 0, 0])
                                
                                all_data.append({
                                    "itemid" : b.get('itemid'),
                                    "shopid" : b.get('shopid'),
                                    "name" : b.get('name'),
                                    "label_ids" : b.get('label_ids'),
                                    "currency" : b.get('currency'),
                                    "stock" : b.get('stock'),
                                    "status" : b.get('status'),
                                    "ctime": b.get('ctime'),
                                    "sold": i.get('sold') if i.get('sold') else b.get('sold'),
                                    "historical_sold": i.get('historical_sold') if i.get('historical_sold') is not None else b.get('historical_sold'),
                                    "catid" : b.get('catid'),
                                    "brand" : b.get('brand'),
                                    "liked_count" : b.get('liked_count'),
                                    "cmt_count": b.get('cmt_count'),
                                    "flag" : b.get('flag'),
                                    "cb_option" : b.get('cb_option'),
                                    "discount": b.get('discount'),
                                    "shop_location": b.get('shop_location'),
                                    "price": b.get('price') / 100000 if b.get('price') else 0,
                                    "rating_star": rating_info.get('rating_star'),
                                    "rating_count": r_count_list[0],
                                    "one_rating": r_count_list[1],
                                    "two_rating": r_count_list[2],
                                    "three_rating": r_count_list[3],
                                    "four_rating": r_count_list[4],
                                    "five_rating": r_count_list[5]
                                })
                        except Exception as e:
                            continue
                
                page.listen.stop()
                # Nghỉ giữa các trang để tránh bị quét
                time.sleep(random.uniform(3, 7))

        if all_data:
            # Loại bỏ trùng lặp ngay trong phiên cào này nếu có
            df = pd.DataFrame(all_data).drop_duplicates(subset=['itemid', 'shopid'])
            output_file = f"Shopee_Data_{timestamp_str}.xlsx"
            df.to_excel(output_file, index=False)
            print(f"\n✅ Thành công! Đã lưu {len(df)} sản phẩm vào {output_file}")
            
    except Exception as e:
        print(f"💥 Lỗi hệ thống: {e}")
    finally:
        page.quit()

if __name__ == "__main__":
    extract_shopee_home_appliances()
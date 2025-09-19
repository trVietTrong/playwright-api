import os
import time
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright
import requests

# Load biến môi trường
load_dotenv()

USERNAME = os.getenv("LOGIN_USERNAME")
PASSWORD = os.getenv("LOGIN_PASSWORD")
DONE_URL = os.getenv("DONE_URL")

app = Flask(__name__)

def autofill_order(data):
    row_index = data.get("rowIndex")
    ma_b = str(data.get("ma_b", "")).strip()
    don_gia_chuyen = data.get("don_gia_chuyen")
    don_gia_chuyen_number = int(''.join(filter(str.isdigit, str(don_gia_chuyen) or "0")))

    phi_luu_ca = data.get("phi_luu_ca", 0)
    phi_luu_ca_number = int(''.join(filter(str.isdigit, str(phi_luu_ca) or "0")))

    phi_rot_diem = data.get("phi_rot_diem", 0)
    phi_rot_diem_number = int(''.join(filter(str.isdigit, str(phi_rot_diem) or "0")))

    #___________________________________________]
    ve_bp_tan_thanh = data.get("ve_bp_tan_thanh", 0)
    ve_bp_tan_thanh_number = int(''.join(filter(str.isdigit, str(ve_bp_tan_thanh) or "0")))

    ve_bp_huu_nghi = data.get("ve_bp_huu_nghi", 0)
    ve_bp_huu_nghi_number = int(''.join(filter(str.isdigit, str(ve_bp_huu_nghi) or "0")))

    ve_viettel = data.get("ve_viettel", 0)
    ve_viettel_number = int(''.join(filter(str.isdigit, str(ve_viettel) or "0")))

    ve_bai_tq = data.get("ve_bai_tq", 0)
    ve_bai_tq_number = int(''.join(filter(str.isdigit, str(ve_bai_tq) or "0")))

    can_xe_rong = data.get("can_xe_rong", 0)
    can_xe_rong_number = int(''.join(filter(str.isdigit, str(can_xe_rong) or "0")))

    phi_keo_hang = data.get("phi_keo_hang", 0)
    phi_keo_hang_number = int(''.join(filter(str.isdigit, str(phi_keo_hang) or "0")))

    #___________________________________________________________________



    phi_khac = data.get("phi_khac", 0)
    phi_khac_number = int(''.join(filter(str.isdigit, str(phi_khac) or "0")))

    ly_do_phat_sinh = data.get("ly_do_phat_sinh", "")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://transport.sonthanh.net.vn/")

        # Đăng nhập
        page.fill('input[placeholder="Tên đăng nhập"]', USERNAME)
        page.fill('input[placeholder="Mật khẩu"]', PASSWORD)
        page.click('button[type="submit"] >> text=Đăng nhập')

        page.wait_for_load_state("networkidle")
        page.locator("div.toggle-icon-container svg").click()

        time.sleep(1)
        page.locator("p.w-full.whitespace-nowrap", has_text="Đơn hàng").first.click()
        time.sleep(1)
        page.locator("p.w-full.py-1.whitespace-nowrap", has_text="Danh sách đơn hàng").click()

        time.sleep(1)
        page.click("body")

        ma_b = ma_b.strip()
        # Sau khi search
        page.fill('input[placeholder="Tìm kiếm theo mã đơn hàng"]', ma_b)
        page.press('input[placeholder="Tìm kiếm theo mã đơn hàng"]', "Enter")

        cells = page.locator("td.text-blue-500")
        count = cells.count()
        print("Found:", count)
        for i in range(count):
            print(i, cells.nth(i).inner_text())

        locator = page.locator("td.whitespace-nowrap", has_text=ma_b)
        locator.first.wait_for(state="visible")
        locator.first.click()

        page.locator("p.normal-tab", has_text="Thu - Chi").click()
        page.get_by_role("button", name="Chỉnh sửa chi phí").click()

        # Nhập chi phí
        chi_input = page.locator("tr.table-hover-row", has_text="Cước vận chuyển") \
                        .locator("input[placeholder='Chi bình thường']")
        chi_input.wait_for(timeout=5000)
        chi_input.fill(str(don_gia_chuyen_number))

        # Lưu ca
        luu_ca_input = page.locator("tr.table-hover-row", has_text="Lưu ca xe") \
                           .locator("input[placeholder='Chi bình thường']")
        luu_ca_input.wait_for(timeout=5000)
        luu_ca_input.fill(str(phi_luu_ca_number))

        # Rớt điểm
        rot_diem_input = page.locator("tr.table-hover-row", has_text="Phí giao 2 điểm") \
                             .locator("input[placeholder='Chi bình thường']")
        rot_diem_input.wait_for(timeout=5000)
        rot_diem_input.fill(str(phi_rot_diem_number or "0"))


        # Tan Thanh
        ve_bp_tan_thanh_input = page.locator("tr.table-hover-row", has_text="Biên phòng Tân Thanh") \
            .locator("input[placeholder='Chi bình thường']")
        ve_bp_tan_thanh_input.wait_for(timeout=5000)
        ve_bp_tan_thanh_input.fill(str(ve_bp_tan_thanh_number or "0"))


        # Huu Nghi
        ve_bp_huu_nghi_input = page.locator("tr.table-hover-row", has_text="Biên phòng Hữu Nghị") \
            .locator("input[placeholder='Chi bình thường']")
        ve_bp_huu_nghi_input.wait_for(timeout=5000)
        ve_bp_huu_nghi_input.fill(str(ve_bp_huu_nghi_number or "0"))

        # Viettel
        ve_viettel_input = page.locator("tr.table-hover-row", has_text="Vé bãi Viettel") \
            .locator("input[placeholder='Chi bình thường']")
        ve_viettel_input.wait_for(timeout=5000)
        ve_viettel_input.fill(str(ve_viettel_number or "0"))

        # Bai TQ
        ve_bai_tq_input = page.locator("tr.table-hover-row", has_text="Vé bãi Trung Quốc") \
            .locator("input[placeholder='Chi bình thường']")
        ve_bai_tq_input.wait_for(timeout=5000)
        ve_bai_tq_input.fill(str(ve_bai_tq_number or "0"))

        # Can xe rong
        can_xe_rong_input = page.locator("tr.table-hover-row", has_text="Cân xe rỗng") \
            .locator("input[placeholder='Chi bình thường']")
        can_xe_rong_input.wait_for(timeout=5000)
        can_xe_rong_input.fill(str(can_xe_rong_number or "0"))

        # Phi keo hang
        phi_keo_hang_input = page.locator("tr.table-hover-row", has_text="Phí kéo hàng") \
            .locator("input[placeholder='Chi bình thường']")
        phi_keo_hang_input.wait_for(timeout=5000)
        phi_keo_hang_input.fill(str(phi_keo_hang_number or "0"))


        #  phí khác
        phi_khac_input = page.locator("tr.table-hover-row", has_text="Phí khác") \
                                  .locator("input[placeholder='Chi bình thường']")
        phi_khac_input.wait_for(timeout=5000)
        phi_khac_input.fill(str(phi_khac_number))

        # Ghi chu
        ghi_chu_input = page.locator("tr.table-hover-row", has_text="Phí khác") \
            .locator('input[placeholder="Ghi chú"]')
        ghi_chu_input.wait_for(timeout=5000)
        ghi_chu_input.fill(ly_do_phat_sinh)

        page.locator("button", has_text="Cập nhật").click()
        page.wait_for_timeout(3000)

        print(page.url)

        # Gọi lại Apps Script để đánh dấu done
        if row_index and DONE_URL:
            try:
                requests.get(DONE_URL, params={"rowIndex": row_index})
                print(f"✅ Đã gửi yêu cầu đánh dấu 'done' cho dòng {row_index}")
            except Exception as e:
                print(f"❌ Không thể gửi đánh dấu 'done': {e}")

        browser.close()

@app.route("/webhook", methods=["POST"])
def webhook():
    try:
        data = request.get_json()

        if "ma_b" in data and "don_gia_chuyen" in data:
            autofill_order(data)
            return jsonify({"status": "success"}), 200

        elif "orders" in data:
            for order in data["orders"]:
                if "ma_b" in order and "don_gia_chuyen" in order:
                    autofill_order(order)
                    time.sleep(2)
            return jsonify({"status": "success", "count": len(data["orders"])}), 200

        else:
            return jsonify({"error": "Dữ liệu không hợp lệ"}), 400

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8765)

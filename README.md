# FINE-TUNING DEEPSEEK-OCR WITH VIETNAMESE DATASET

## 1. Giới thiệu đồ án

Đồ án **Fine-tuning DeepSeek-OCR with Vietnamese Dataset** nhằm mục tiêu cải thiện chất lượng nhận dạng ký tự quang học (OCR) cho tiếng Việt bằng cách fine-tune mô hình **DeepSeek-OCR** trên bộ dữ liệu tiếng Việt.

Nội dung chính của đồ án bao gồm:
- Thu thập và xử lý dữ liệu OCR tiếng Việt
- Huấn luyện (fine-tuning) mô hình DeepSeek-OCR
- So sánh mô hình gốc (original) và mô hình đã fine-tune
- Đánh giá chất lượng bằng chỉ số **CER (Character Error Rate)**

---

## 2. Cấu trúc thư mục dự án

Dưới đây là mô tả chi tiết các thư mục và file trong dự án:

```

.
├── CER-model/
├── DATA/
├── model_train_finetuning/
├── ocr_dataset/
├── preprocessing-data/
├── results/
├── Train-model-finetuning/
└── README.md

````

### 2.1. Thư mục `CER-model/`

Thư mục này chứa **2 file Jupyter Notebook (.ipynb)** dùng để chạy OCR và tính **CER**:

- `original_model.ipynb`  
  → Chạy mô hình **DeepSeek-OCR gốc** trên tập test và tính CER.

- `fine-tuning_model.ipynb`  
  → Chạy mô hình **DeepSeek-OCR đã fine-tune** trên cùng tập test và tính CER.

Mục đích: So sánh trực tiếp chất lượng OCR giữa mô hình gốc và mô hình fine-tuning.

---

### 2.2. Thư mục `DATA/`

Thư mục chứa dữ liệu gốc được clone từ GitHub:

🔗 **Nguồn dữ liệu**:  
https://github.com/nghiangh/UIT-HWDB-dataset

Bao gồm:
- **File zip dữ liệu gốc** clone trực tiếp từ repository
- **File zip dữ liệu đã được split** thành 3 tập:
  - `train` – 70%
  - `val` – 15%
  - `test` – 15%
- **File xử lý ảnh** (dùng để chuẩn hóa, resize, hoặc tiền xử lý hình ảnh trước khi tạo dataset OCR)

---

### 2.3. Thư mục `model_train_finetuning/`

Thư mục này chứa:
- **File zip của mô hình DeepSeek-OCR đã fine-tune**

Mục đích:
- Load lại mô hình đã train để chạy OCR
- Không cần train lại nếu chỉ muốn inference và đánh giá

---

### 2.4. Thư mục `ocr_dataset/`

Thư mục này chứa **dataset OCR đã được xử lý hoàn chỉnh**, có thể sử dụng trực tiếp cho:
- Huấn luyện mô hình
- Chạy OCR
- Đánh giá CER

Dataset trong thư mục này được tạo ra từ các bước xử lý trong `preprocessing-data/`.

---

### 2.5. Thư mục `preprocessing-data/`

Thư mục gồm **3 file xử lý dữ liệu**, phục vụ quá trình tiền xử lý:

- Chuẩn hóa đường dẫn ảnh
- Ghép ảnh với ground-truth text
- Chuyển dữ liệu về format phù hợp với DeepSeek-OCR

Đây là bước quan trọng để đảm bảo dữ liệu đầu vào đúng chuẩn cho mô hình.

---

### 2.6. Thư mục `results/`

Thư mục chứa **kết quả OCR đã chạy xong**:

- `original_model_results.json`  
  → Kết quả OCR của mô hình **original**

- `fine-tuning_model_results.json`  
  → Kết quả OCR của mô hình **fine-tuned**

Mỗi file JSON bao gồm:
- Đường dẫn ảnh
- Ground-truth
- Text dự đoán từ mô hình

---

### 2.7. Thư mục `Train-model-finetuning/`

Thư mục này chứa:
- **1 file Jupyter Notebook (.ipynb)** dùng để:
  - Load mô hình DeepSeek-OCR gốc
  - Fine-tune trên dataset tiếng Việt
  - Lưu lại model sau khi huấn luyện

---

## 3. Hướng dẫn chạy toàn bộ dự án

### Bước 1: Clone dữ liệu

Clone repository dataset về máy hoặc Google Colab:

```bash
git clone https://github.com/nghiangh/UIT-HWDB-dataset
````

Hoặc tải file zip và giải nén vào thư mục `DATA/`.

---

### Bước 2: Tiền xử lý dữ liệu

Chạy lần lượt **3 file trong thư mục `preprocessing-data/`** để:

* Xử lý ảnh
* Chuẩn hóa dữ liệu
* Tạo dataset OCR hoàn chỉnh

Sau bước này, dữ liệu đầu ra sẽ được lưu trong thư mục `ocr_dataset/`.

---

### Bước 3: Chạy OCR với mô hình Original

1. Upload lên **Google Colab**:

   * File notebook OCR của mô hình original
   * Thư mục `ocr_dataset/`
   * Thư mục ảnh tương ứng

2. Mở file `.ipynb` trong `CER-model/` (mô hình original)

3. Chạy toàn bộ notebook để:

   * OCR tập test
   * Tính chỉ số CER
   * Lưu kết quả vào file JSON

---

### Bước 4: Train mô hình Fine-tuning

1. Upload lên **Google Colab**:

   * File `.ipynb` trong `Train-model-finetuning/`
   * Thư mục `ocr_dataset/`

2. Chạy notebook để:

   * Load mô hình DeepSeek-OCR gốc
   * Fine-tune trên dataset tiếng Việt
   * Lưu mô hình đã train vào `model_train_finetuning/`

Khuyến nghị sử dụng GPU (T4 / A100) để giảm thời gian train.

---

### Bước 5: Chạy OCR với mô hình Fine-tuned

1. Upload lên **Google Colab**:

   * File notebook OCR của mô hình fine-tuned
   * Thư mục `ocr_dataset/`
   * Model đã fine-tune

2. Chạy notebook để:

   * OCR tập test
   * Tính CER
   * So sánh với mô hình original

---

## 4. Ghi chú bổ sung

* Toàn bộ thí nghiệm được thực hiện trên cùng tập test để đảm bảo tính công bằng.
* CER được sử dụng vì phù hợp với bài toán OCR tiếng Việt (nhạy với lỗi ký tự, dấu, khoảng trắng).
* Có thể mở rộng thêm dataset hoặc fine-tune thêm epoch để cải thiện kết quả.

---

## 5. Kết luận

Đồ án cho thấy việc fine-tuning DeepSeek-OCR với dữ liệu tiếng Việt giúp cải thiện rõ rệt chất lượng OCR so với mô hình gốc, đặc biệt trong các văn bản có dấu và cấu trúc phức tạp.

---

**Trần Vũ Đình Chính:**  
**Tên đồ án:** Fine-tuning DeepSeek-OCR with Vietnamese Dataset

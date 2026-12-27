import cv2
import tkinter as tk
from tkinter import messagebox
from threading import Thread


def start_tracking():
    def tracking():
        cap = cv2.VideoCapture(0)

        if not cap.isOpened():
            messagebox.showerror("Hata", "Kamera açılamadı!")
            return

        # İlk kareyi oku
        ret, frame = cap.read()
        if not ret:
            messagebox.showerror("Hata", "Kameradan veri alınamıyor!")
            cap.release()
            return

        # Çerçeve boyutları ve seviyeler
        frame_height, frame_width = frame.shape[:2]
        level1 = frame_height // 3
        level2 = 2 * frame_height // 3

        # Kullanıcıdan nesne seçimi
        bbox = cv2.selectROI("Nesneyi Secin", frame, False)
        cv2.destroyWindow("Nesneyi Secin")  # Seçim penceresini kapat
        if bbox[2] == 0 or bbox[3] == 0:  # Geçerli bir seçim yapılmadıysa
            messagebox.showerror("Hata", "Geçerli bir nesne seçimi yapılmadı!")
            cap.release()
            return

        # İzleyici başlatma
        tracker = cv2.TrackerCSRT_create()
        tracker.init(frame, bbox)
        current_level = -1

        while True:
            ret, frame = cap.read()
            if not ret:
                messagebox.showerror("Hata", "Kameradan veri okunamıyor!")
                break

            # Takip işlemi
            success, bbox = tracker.update(frame)
            if success:
                x, y, w, h = map(int, bbox)
                center_y = y + h // 2

                # Seviye çizgileri
                cv2.line(frame, (0, level1), (frame_width, level1), (0, 255, 0), 2)
                cv2.line(frame, (0, level2), (frame_width, level2), (0, 255, 0), 2)

                # Dikdörtgen ve seviye bilgisi
                cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
                cv2.putText(frame, f"Merkez Y: {center_y}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                # Seviye kontrolü
                if center_y < level1 and current_level != 0:
                    print("1. seviyeye ulaşıldı.")
                    current_level = 0
                elif level1 <= center_y < level2 and current_level != 1:
                    print("2. seviyeye ulaşıldı.")
                    current_level = 1
                elif center_y >= level2 and current_level != 2:
                    print("3. seviyeye ulaşıldı.")
                    current_level = 2
            else:
                cv2.putText(frame, "Takip başarısız!", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

            # Kameradan görüntü göster
            cv2.imshow("Kamera", frame)

            # 'q' tuşu ile çıkış
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()

    # Takibi ayrı bir thread üzerinde çalıştır
    Thread(target=tracking, daemon=True).start()


# Tkinter arayüzü
def create_gui():
    root = tk.Tk()
    root.title("Nesne Takip Sistemi")

    tk.Label(root, text="Nesne Takip Sistemine Hoşgeldiniz!", font=("Arial", 14)).pack(pady=10)
    tk.Button(root, text="Takibi Başlat", command=start_tracking, font=("Arial", 12)).pack(pady=10)
    tk.Button(root, text="Çıkış", command=root.quit, font=("Arial", 12)).pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    create_gui()

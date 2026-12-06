#!/bin/bash
# Tugas 11 - Script Otomasi Perusahaan
#
# Skenario yang dipilih: 3. Health check periodik
#
# Skeleton ini memberi kerangka umum. Isi TODO sesuai skenario pilihan kelompok.

set -euo pipefail

LOG_FILE="/opt/provision/provision.log"

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

log "Provisioning dimulai - simulasi VM baru menyala"

# Skenario Health Check:
# Service dummy (web server Python, port 8080) dicek tiap 5 detik.
# Untuk demo, service dimatikan di siklus ke-4 (simulasi crash) dan
# dinyalakan lagi di siklus ke-8 (simulasi recovery).
PORT=8080
INTERVAL=5

python3 -m http.server "$PORT" --directory /tmp > /dev/null 2>&1 &
SERVICE_PID=$!
sleep 1
log "Service dummy dinyalakan (PID $SERVICE_PID, port $PORT)"

# Loop health check berjalan di background agar provisioning bisa selesai
(
    count=0
    while true; do
        count=$((count + 1))

        if [ "$count" -eq 4 ]; then
            log "[DEMO] Simulasi crash: service dummy dimatikan"
            kill "$SERVICE_PID" 2>/dev/null || true
        fi

        if [ "$count" -eq 8 ]; then
            log "[DEMO] Simulasi recovery: service dummy dinyalakan ulang"
            python3 -m http.server "$PORT" --directory /tmp > /dev/null 2>&1 &
            SERVICE_PID=$!
            sleep 1
        fi

        if ! curl -sf --max-time 3 "http://localhost:$PORT/" > /dev/null; then
            log "PERINGATAN: service di port $PORT MATI / tidak merespons! (cek #$count)"
        else
            log "Service sehat (cek #$count)"
        fi

        sleep "$INTERVAL"
    done
) &

log "Provisioning selesai"

# Jaga container tetap hidup agar bisa diamati (hapus baris ini jika skenario
# kalian memang dimaksudkan untuk exit setelah selesai, mis. one-shot backup).
tail -f /dev/null

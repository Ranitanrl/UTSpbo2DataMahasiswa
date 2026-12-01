<?php
header('Content-Type: application/json; charset=UTF-8');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, PUT, PATCH, DELETE, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') { http_response_code(204); exit; }

require __DIR__ . '/config.php';

function respond($code, $status, $message, $data = null) {
    http_response_code($code);
    echo json_encode(['status' => $status, 'message' => $message, 'data' => $data]);
    exit;
}

$method = $_SERVER['REQUEST_METHOD'];
$input  = json_decode(file_get_contents('php://input'), true) ?? [];
$id     = isset($_GET['id']) ? (int)$_GET['id'] : null;

function validasi($in) {
    foreach (['nim', 'nama', 'jurusan', 'angkatan', 'ipk'] as $f) {
        if (!isset($in[$f]) || trim((string)$in[$f]) === '') {
            respond(422, false, "Field '$f' tidak boleh kosong");
        }
    }
    if (!preg_match('/^\d{4}$/', trim((string)$in['angkatan']))) {
        respond(422, false, 'Angkatan harus 4 digit tahun, contoh 2024');
    }
    if (!is_numeric($in['ipk']) || $in['ipk'] < 0 || $in['ipk'] > 4) {
        respond(422, false, 'IPK harus angka 0.00 - 4.00');
    }
}

try {
    switch ($method) {
        case 'GET':
            if ($id) {
                $st = $pdo->prepare('SELECT * FROM mahasiswa WHERE id = ?');
                $st->execute([$id]);
                $row = $st->fetch();
                if (!$row) respond(404, false, 'Data tidak ditemukan');
                respond(200, true, 'OK', $row);
            }
            $rows = $pdo->query('SELECT * FROM mahasiswa ORDER BY id DESC')->fetchAll();
            respond(200, true, 'OK', $rows);

        case 'POST':
            validasi($input);
            $st = $pdo->prepare('INSERT INTO mahasiswa (nim, nama, jurusan, angkatan, ipk) VALUES (?,?,?,?,?)');
            $st->execute([trim($input['nim']), trim($input['nama']), trim($input['jurusan']), (int)$input['angkatan'], $input['ipk']]);
            respond(201, true, 'Data berhasil ditambahkan', ['id' => (int)$pdo->lastInsertId()]);

        case 'PUT':
        case 'PATCH':
            if (!$id) respond(400, false, 'Parameter id wajib diisi');
            validasi($input);
            $st = $pdo->prepare('UPDATE mahasiswa SET nim=?, nama=?, jurusan=?, angkatan=?, ipk=? WHERE id=?');
            $st->execute([trim($input['nim']), trim($input['nama']), trim($input['jurusan']), (int)$input['angkatan'], $input['ipk'], $id]);
            respond(200, true, 'Data berhasil diubah');

        case 'DELETE':
            if (!$id) respond(400, false, 'Parameter id wajib diisi');
            $st = $pdo->prepare('DELETE FROM mahasiswa WHERE id = ?');
            $st->execute([$id]);
            if ($st->rowCount() === 0) respond(404, false, 'Data tidak ditemukan');
            respond(200, true, 'Data berhasil dihapus');

        default:
            respond(405, false, 'Method tidak diizinkan');
    }
} catch (PDOException $e) {
    if ($e->getCode() == 23000) respond(409, false, 'NIM sudah terdaftar');
    respond(500, false, 'Kesalahan server: ' . $e->getMessage());
}
public class MenuMakanan {
    String nama;
    double harga;
    String deskripsi;
    String kategori;

    public MenuMakanan(String nama, double harga, String deskripsi, String kategori) {
        this.nama = nama;
        this.harga = harga;
        this.deskripsi = deskripsi;
        this.kategori = kategori;
    }

    public void tampilkanMenu() {
        System.out.println("Nama: " + nama);
        System.out.println("Harga: " + harga);
        System.out.println("Deskripsi: " + deskripsi);
        System.out.println("Kategori: " + kategori);
    }
}
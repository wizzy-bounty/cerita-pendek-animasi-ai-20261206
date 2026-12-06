import os

STORY = """Bengkel Sayap

Di gang sempit belakang pasar, Nenek Rukmi membuka bengkel sayap. Ia menjahit sayap burung gereja, menambal layang-layang, dan memberi bulu pada pesawat kertas yang takut terbang. Suatu sore Bimo datang membawa pesawat berisi surat untuk kakaknya di seberang laut. “Sudah tiga kali kukirim. Pesawatku selalu pulang kosong.”

Nenek Rukmi menjahitkan sehelai bulu putih dari selendangnya. Pesawat itu melesat melewati atap seng, kabel listrik, dan menara air. Di atas laut, merpati hitam terbang sejajar sebentar, lalu hilang dalam awan. Malamnya pesawat kembali basah oleh embun. Surat Bimo hilang, tetapi di sayapnya terikat benang biru—warna gelang kakaknya—dan sehelai bulu hitam.

Nenek Rukmi memegang bulu hitam itu lama sekali. Itu bulu merpati suaminya, yang tak pernah pulang dari perang. Ia menempelkannya di jendela, seolah menunggu pemiliknya mengetuk kaca. Bimo melipat pesawat baru. Kali ini ia tidak menulis “balaslah”, melainkan “aku tahu pesanku sampai.”"""


OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, OUTPUT_FILENAME), "w", encoding="utf-8", newline="\n") as entry:
        entry.write(STORY)


if __name__ == "__main__":
    main()

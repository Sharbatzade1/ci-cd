# Python CI/CD Pipeline (GitHub Actions Case Study)

![Python CI/CD Pipeline](https://github.com/Sharbatzade1/ci-cd/actions/workflows/pipeline.yml/badge.svg)

Bu layihə **GitHub Actions** istifadə edilərək qurulmuş tam avtomatlaşdırılmış **CI/CD (Continuous Integration / Continuous Delivery)** pipeline nümunəsidir.

## Pipeline Arxitekturası

`main` branch-ə hər yeni kod göndərildikdə (`git push`) workflow avtomatik olaraq 3 ardıcıl mərhələdə işə düşür:

1. **CI — Kod Stili və Unit Testlər (`lint-and-test`):**
   - `flake8` ilə Python kodunun sintaksis və stil yoxlanışı aparılır.
   - `pytest` ilə avtomatik unit testlər icra olunur.
   - *Qeyd:* Testlərdən hər hansı biri uğursuz olarsa, pipeline dərhal dayanır və növbəti mərhələlərə icazə verilmir.

2. **Build — Məhsulun Paketlənməsi (`build-package`):**
   - Testlər uğurla keçdikdən sonra (`needs: lint-and-test`) layihə faylları arxivlənir (`.zip`) və **GitHub Artifact** kimi yadda saxlanılır.

3. **CD — Avtomatik Release (`deploy-release`):**
   - Build mərhələsi bitdikdən sonra (`needs: build-package`) hazır arxiv avtomatik olaraq **GitHub Releases** bölməsində yeni versiya teqi (`v1.0.x`) ilə dərc olunur.

## Layihə Strukturu

- `.github/workflows/pipeline.yml` — GitHub Actions CI/CD konfiqurasiya faylı
- `calculator.py` — Əsas tətbiq modulu
- `test_calculator.py` — `pytest` unit testləri
- `requirements.txt` — Layihə asılılıqları (`dependencies`)

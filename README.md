# Kidney Disease Classification
 
A deep-learning project that classifies kidney CT scan images as **Tumor** or **Normal**. It fine-tunes a pre-trained VGG16 model and wraps the work in a modular, config-driven pipeline that is versioned with DVC, tracked with MLflow, served through a small Flask web app and packaged with Docker. A GitHub Actions workflow builds the image, pushes it to AWS ECR and redeploys it on an EC2 runner.


 
## What it does
 
1. Downloads a kidney CT scan dataset (465 images, 2 classes) from Google Drive.
2. Loads VGG16 with ImageNet weights, freezes it and adds a two-class softmax head.
3. Trains the head with data augmentation (rotation, flips, shifts, shear, zoom).
4. Evaluates the model and saves the metrics to `scores.json`.
5. Serves predictions: upload a CT image in the browser and get Tumor or Normal back.
 
## Pipeline
 
The four stages are defined in `dvc.yaml`, so `dvc repro` reruns only what changed.
 
| Stage | Script | Output |
| --- | --- | --- |
| `ingestion_pipeline` | `pipeline/ingestion_pipeline.py` | Dataset in `artifacts/data_ingestion/` |
| `prepare_base_model` | `pipeline/prepare_base_model_pipeline.py` | VGG16 base and updated model in `artifacts/prepare_base_model/` |
| `training` | `pipeline/model_training.py` | `artifacts/training/model.h5` |
| `evaluation` | `pipeline/evaluation_mlflow.py` | `scores.json` |
 
Settings live in two files: `config/config.yaml` (paths and data source) and `params.yaml` (hyperparameters).
 
| Parameter | Value |
| --- | --- |
| Image size | 224 x 224 x 3 |
| Batch size | 16 |
| Epochs | 1 |
| Learning rate | 0.01 |
| Augmentation | On |
| Base weights | ImageNet |
 
## Tech stack
 
Python, TensorFlow/Keras (VGG16), DVC, MLflow, Flask, Flask-CORS, gdown, Docker, GitHub Actions, AWS (ECR and EC2).
 
## Project structure
 
```
Kidney_Disease_Classification/
├── config/config.yaml          Paths and data source
├── params.yaml                 Hyperparameters
├── dvc.yaml, dvc.lock          DVC pipeline definition and locked state
├── main.py                     Runs all stages in order
├── app.py                      Flask app (UI, /predict, /train)
├── scores.json                 Latest evaluation metrics
├── model/model.h5              Model used by the web app
├── Dockerfile                  Container image for the web app
├── .github/workflows/main.yaml CI/CD workflow (build, push to ECR, deploy)
├── research/                   Notebooks used to develop each stage
├── templates/index.html        Web page
└── src/cnnClassifier/
    ├── components/             Ingestion, base model, training, evaluation
    ├── config/                 ConfigurationManager
    ├── entity/                 Config dataclasses
    ├── pipeline/               One runner per stage, plus prediction
    ├── constants/
    └── utils/
```
 
## Getting started
 
```bash
git clone https://github.com/harshattri4586/Kidney_Disease_Classification.git
cd Kidney_Disease_Classification
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
 
Run the whole pipeline (downloads the data first):
 
```bash
dvc repro            # or: python main.py
```
 
Start the web app:
 
```bash
python app.py        # opens on http://localhost:8080
```
 
| Route | Method | Purpose |
| --- | --- | --- |
| `/` | GET | Upload page |
| `/predict` | POST | Takes `{"image": "<base64>"}` and returns `[{"image": "Tumor"}]` or `[{"image": "Normal"}]` |
| `/train` | GET, POST | Runs `dvc repro` |
 
### Docker
 
```bash
docker build -t kidney-classifier .
docker run -p 8080:8080 kidney-classifier
```
 
The app is then available on http://localhost:8080. The image serves the model in `model/model.h5`; it does not run training.
 
### CI/CD to AWS
 
`.github/workflows/main.yaml` runs on every push to `main` (except README changes) in three jobs:
 
| Job | Runs on | What it does |
| --- | --- | --- |
| Continuous Integration | GitHub-hosted runner | Placeholder lint and test steps |
| Continuous Delivery | GitHub-hosted runner | Builds the Docker image and pushes it to Amazon ECR |
| Continuous Deployment | Self-hosted runner on EC2 | Pulls the image from ECR and runs it on port 8080 |
 
Add these repository secrets before running it: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`, `ECR_REPOSITORY_NAME` and `AWS_ECR_LOGIN_URI`. The EC2 instance needs Docker installed and a GitHub self-hosted runner registered to this repository. Open port 8080 in the instance's security group.
 
### MLflow
 
Start the tracking server in a second terminal:
 
```bash
mlflow ui
```
 
Then uncomment `evaluation.log_into_mlflow()` in `src/cnnClassifier/pipeline/evaluation_mlflow.py`. The tracking address (`http://127.0.0.1:5000`) is set in `config/configuration.py`. Each run logs the parameters and metrics, and registers the model as `VGG16Model`.
 
## Results
 
The three numbers below come from different runs and are not directly comparable.
 
| Run | Accuracy | Loss | Notes |
| --- | --- | --- | --- |
| Training notebook | 0.75 (validation) | 2.14 | Final epoch, 20% validation split |
| MLflow notebook | 0.86 | 1.23 | 139 images, 30% split |
| `dvc repro` with `EPOCHS: 1` | 0.55 | 14.58 | Saved in `scores.json` |
 
## Known limitations and next steps
 
- [ ] Train for more epochs. The current `params.yaml` sets a single epoch, which gives the weak `scores.json` result.
- [ ] Use one validation split for both training (20%) and evaluation (30%). Today the two splits overlap, so evaluation scores can look better than they are.
- [ ] Evaluate on a separate test set and report precision, recall and a confusion matrix, not only accuracy.
- [ ] Turn MLflow logging on inside the DVC evaluation stage.
- [ ] Replace the placeholder lint and test steps in the workflow with real ones, for example `ruff` and `pytest`.
- [ ] Add a `.dockerignore` so the image does not include `research/`, `.git` and other files it does not need.
- [ ] Add unit tests, and move `model.h5` out of git history into DVC remote storage.
 
## Author
 
Harshvardhan, B.Tech CSE (AI and ML), GL Bajaj Institute of Technology and Management, Greater Noida
GitHub: [harshattri4586](https://github.com/harshattri4586)
 
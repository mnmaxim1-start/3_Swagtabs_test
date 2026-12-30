FROM conda/miniconda3
WORKDIR /src
COPY environment.yml .
COPY requirements.txt .
ENV PATH="/opt/conda/envs/$(cat environment.yml | grep name | cut -d' ' -f2)/bin:/opt/conda/bin:$PATH"
RUN echo "source activate $(cat environment.yml | grep name | cut -d' ' -f2)" >> ~/.bashrc
RUN conda env create -f environment.yml
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ .
COPY conftest.py .
CMD ["sh", "-c", "pytest tests/ --alluredir=allure-results && allure serve allure-results"]
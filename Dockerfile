FROM nvidia/cuda:12.6.1-devel-ubuntu20.04

WORKDIR /DC

RUN apt-get update && \
    apt-get install -y python3-pip git&& \
    rm -rf /var/lib/apt/lists/*

RUN pip install uv

COPY .python-version .
RUN uv python install

COPY pyproject.toml uv.lock .
RUN uv sync --frozen

COPY . .

CMD [ "uv", "run", "python", "-m", "main"]
FROM rasa/rasa:3.11.0-full

WORKDIR /app
COPY . /app

RUN pip install --no-cache-dir rasa-pro

ENV RASA_PRO_LICENSE=$RASA_PRO_LICENSE
ENV OPENAI_API_KEY=$OPENAI_API_KEY

CMD ["run", "--enable-api", "--cors", "*"]
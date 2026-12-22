ARG BUILD_FROM
FROM $BUILD_FROM
WORKDIR /opt/mnd_sync
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
# with-contenv: s6 clears the environment, so SUPERVISOR_TOKEN and TZ would not reach the app without it
CMD ["/usr/bin/with-contenv", "python3", "-m", "app"]

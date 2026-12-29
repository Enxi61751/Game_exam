FROM docker.io/library/python:3.12.10-slim-bookworm@sha256:fd95fa221297a88e1cf49c55ec1828edd7c5a428187e67b5d1805692d11588db
COPY test.sh instance.json /tests/
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:02b6731c012cb5fa29c7f074afcbae95dbb57f03982d2675c60136ca6f22c0d0 /grade.py /tests/grade.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:02b6731c012cb5fa29c7f074afcbae95dbb57f03982d2675c60136ca6f22c0d0 /reducers.py /tests/reducers.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:02b6731c012cb5fa29c7f074afcbae95dbb57f03982d2675c60136ca6f22c0d0 /config_schema.py /tests/config_schema.py
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.5@sha256:84f1bcb177f368ec647547952b9ed7411cf0291b9ccd2df664f6aa913e98346b /instance_schema.py /tests/instance_schema.py
COPY --from=ghcr.io/mll-lab-nu/efe:agenticsts-files-0.1.5@sha256:84f1bcb177f368ec647547952b9ed7411cf0291b9ccd2df664f6aa913e98346b /metric_rules.py /tests/metric_rules.py
RUN chmod +x /tests/test.sh
# resources (PROTOCOL §6) # rcb-monitor
COPY --from=ghcr.io/mll-lab-nu/efe:monitor-0.5.0@sha256:ecc5f24f1516ca11711d7c2d3ac07c89f79cd9220812c1244498ec71e352402a /opt/rcb_monitor/rcb_limits.py /tests/rcb_limits.py
COPY rcb_limits.json /tests/rcb_limits.json

FROM docker.io/library/python:3.12.10-slim-bookworm@sha256:fd95fa221297a88e1cf49c55ec1828edd7c5a428187e67b5d1805692d11588db
ENV MPLBACKEND=Agg MPLCONFIGDIR=/tmp/matplotlib PYTHONUNBUFFERED=1 SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy
COPY --from=ghcr.io/mll-lab-nu/efe:vending-bench-files-0.1.1@sha256:735234a15c3654ca00ccd656860fdeb003adcaa57556b916c10aa4e5bdace4b8 /requirements.txt /srv/requirements.txt
RUN pip install --no-cache-dir --no-deps -r /srv/requirements.txt
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:43281bce31bb6cad5bd669947e46bde5a42ff71aaa4848beaaf37968cf95f290 /server.py /srv/server.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:43281bce31bb6cad5bd669947e46bde5a42ff71aaa4848beaaf37968cf95f290 /reducers.py /srv/reducers.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:43281bce31bb6cad5bd669947e46bde5a42ff71aaa4848beaaf37968cf95f290 /config_schema.py /srv/config_schema.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:43281bce31bb6cad5bd669947e46bde5a42ff71aaa4848beaaf37968cf95f290 /contracts.py /srv/contracts.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:43281bce31bb6cad5bd669947e46bde5a42ff71aaa4848beaaf37968cf95f290 /encoding.py /srv/encoding.py
COPY --from=ghcr.io/mll-lab-nu/efe:game-files-0.6.1@sha256:43281bce31bb6cad5bd669947e46bde5a42ff71aaa4848beaaf37968cf95f290 /recording.py /srv/recording.py
COPY --from=ghcr.io/mll-lab-nu/efe:vending-bench-files-0.1.1@sha256:735234a15c3654ca00ccd656860fdeb003adcaa57556b916c10aa4e5bdace4b8 /adapter.py /srv/adapter.py
COPY --from=ghcr.io/mll-lab-nu/efe:vending-bench-files-0.1.1@sha256:735234a15c3654ca00ccd656860fdeb003adcaa57556b916c10aa4e5bdace4b8 /vendor/ /srv/vendor/
COPY --from=ghcr.io/mll-lab-nu/efe:vending-bench-files-0.1.1@sha256:735234a15c3654ca00ccd656860fdeb003adcaa57556b916c10aa4e5bdace4b8 /instance_schema.py /srv/instance_schema.py
COPY instance.json /srv/instance.json
WORKDIR /srv
CMD ["python3", "/srv/server.py"]

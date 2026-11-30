FROM golang:1.27 AS build

WORKDIR /src
COPY go.mod main.go ./
RUN CGO_ENABLED=0 go build -o /status-plataforma .

FROM alpine:3.24

COPY --from=build /status-plataforma /usr/local/bin/status-plataforma

USER nobody

EXPOSE 8080
ENTRYPOINT ["/usr/local/bin/status-plataforma"]

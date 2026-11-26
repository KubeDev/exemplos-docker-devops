FROM golang:1.27 AS build

WORKDIR /src
COPY go.mod main.go ./
RUN CGO_ENABLED=0 go build -o /status-plataforma .

FROM gcr.io/distroless/static-debian13:nonroot

COPY --from=build /status-plataforma /status-plataforma

USER nonroot:nonroot

EXPOSE 8080
ENTRYPOINT ["/status-plataforma"]

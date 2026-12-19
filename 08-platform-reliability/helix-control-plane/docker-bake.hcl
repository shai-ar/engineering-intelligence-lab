group "default" {
  targets = ["local"]
}
target "local" {
  context = "."
  dockerfile = "Dockerfile"
  tags = ["helix-reliability:1.0.0"]
  output = ["type=docker"]
}
target "portable" {
  inherits = ["local"]
  platforms = ["linux/amd64", "linux/arm64"]
  output = ["type=oci,dest=../helix-multiarch.oci.tar"]
}

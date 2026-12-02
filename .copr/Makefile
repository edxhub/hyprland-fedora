.PHONY: prepare goprep cargoprep srpm hyprmod.spec shader-slang.spec

specfile = $(notdir $(if $(suffix $(spec)),$(spec),$(spec).spec))

prepare:
	dnf install --nodocs -y rpm-build rpmdevtools

goprep:
	dnf install --nodocs -y golang git-core
	go env -w GOPROXY=https://golang.org,direct
	go env -w GOSUMDB=sum.golang.org
	bash bundle_go_deps_for_rpm.sh $(specfile)

cargoprep:
	dnf install --nodocs -y cargo tar zstd
	spectool -g ./$(specfile)
	$(eval PKG_NAME := $(shell rpmspec -q --srpm --qf "%{name}" ./$(specfile)))
	$(eval PKG_VER := $(shell rpmspec -q --srpm --qf "%{version}" ./$(specfile)))
	$(eval SRC0 := $(shell spectool -l ./$(specfile) | awk '/Source0:/ {print $$2}' | xargs basename))
	TMPDIR=$$(mktemp -d) && \
		tar -xf $(SRC0) -C $$TMPDIR && \
		cd $$TMPDIR/* && \
		cargo vendor vendor && \
		tar -caf $(CURDIR)/$(PKG_NAME)-$(PKG_VER)-vendor.tar.zst vendor/ && \
		rm -rf $$TMPDIR

# Pacchetti Go
kitty.spec cliphist.spec nwg-look.spec: goprep

# Pacchetti Rust
awww.spec matugen.spec hyprdim.spec: cargoprep

# Pacchetto Python hyprmod
hyprmod.spec:
	dnf install --nodocs -y python3-pip
	bash update-wheels.sh

# Pacchetto C++ shader-slang (clona repo + submodules)
shader-slang.spec:
	dnf install --nodocs -y git-core tar
	bash fetch_source.sh $(specfile)

# Fallback per tutti gli altri .spec standard
%.spec:
	@true

# Target principale eseguito da Copr
srpm: prepare $(specfile)
	spectool -g ./$(specfile)
	rpmbuild -bs --define "_sourcedir ${PWD}" --define "_specdir ${PWD}" \
		--define "_builddir ${PWD}" --define "_srcrpmdir $(outdir)" --define \
		"_rpmdir ${PWD}" --define "_buildrootdir ${PWD}/.build" $(specfile)

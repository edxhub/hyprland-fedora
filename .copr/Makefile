.PHONY: prepare goprep srpm aylurs-gtk-shell2.spec hyprmod.spec awww.spec

specfile = $(notdir $(if $(suffix $(spec)),$(spec),$(spec).spec))

prepare:
	dnf install --nodocs -y rpm-build rpmdevtools

goprep:
	dnf install --nodocs -y golang git-core
	go env -w GOPROXY=https://golang.org,direct
	go env -w GOSUMDB=sum.golang.org
	bash bundle_go_deps_for_rpm.sh $(specfile)

# Pacchetti Go con vendor bundle tradizionale
kitty.spec cliphist.spec nwg-look.spec: goprep

# Pacchetto Go con go-vendor-tools
aylurs-gtk-shell2.spec:
	dnf install --nodocs -y golang git-core go-vendor-tools python3-specfile
	spectool -g ./$(specfile)
	go_vendor_archive create --config ./go-vendor-tools.toml ./$(specfile)

# Pacchetto Python hyprmod (scarica le wheel da PyPI e aggiorna lo spec)
hyprmod.spec:
	dnf install --nodocs -y python3-pip
	bash update-wheels.sh

# Pacchetto Rust awww
awww.spec:
	dnf install --nodocs -y cargo tar zstd
	spectool -g ./$(specfile)
	tar -xf v*.tar.gz
	cd awww && cargo vendor vendor && tar -caf ../vendor.tar.zst vendor/
	rm -rf awww

# Fallback per tutti gli altri .spec standard
%.spec:
	@true

# Target principale eseguito da Copr
srpm: prepare $(specfile)
	spectool -g ./$(specfile)
	rpmbuild -bs --define "_sourcedir ${PWD}" --define "_specdir ${PWD}" \
		--define "_builddir ${PWD}" --define "_srcrpmdir $(outdir)" --define \
		"_rpmdir ${PWD}" --define "_buildrootdir ${PWD}/.build" $(specfile)

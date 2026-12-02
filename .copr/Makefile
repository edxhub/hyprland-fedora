.PHONY: prepare goprep srpm aylurs-gtk-shell2.spec hyprmod.spec

specfile = $(notdir $(spec))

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
	bash nome_del_tuo_script_hyprmod.sh

# Target principale eseguito da Copr per tutti i pacchetti
srpm: prepare $(specfile)
	spectool -g ./$(specfile)
	rpmbuild -bs --define "_sourcedir ${PWD}" --define "_specdir ${PWD}" \
		--define "_builddir ${PWD}" --define "_srcrpmdir $(outdir)" --define \
		"_rpmdir ${PWD}" --define "_buildrootdir ${PWD}/.build" $(specfile)

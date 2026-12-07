const swiper = new Swiper('.blog .swiper', {
    // Optional parameters
    slidesPerView: 1,
    spaceBetween: 24,
    autoHeight: true,
  
    // Navigation arrows
    navigation: {
      nextEl: '.custom-swiper-button-next',
      prevEl: '.custom-swiper-button-prev',
    },
    breakpoints: {
      900: {
        slidesPerView: 2,
      },
    }
  });
const swiper3 = new Swiper('.metodika .swiper', {
  // Optional parameters
  slidesPerView: 1,
  spaceBetween: 24,
  autoHeight: true,

  // Navigation arrows
  navigation: {
    nextEl: '.custom-swiper-button-next',
    prevEl: '.custom-swiper-button-prev',
  },
  breakpoints: {
    900: {
      slidesPerView: 2,
    },
  }
});
const swiper4 = new Swiper('.our-coaches .swiper', {
  // Optional parameters
  slidesPerView: 1.8,
  spaceBetween: 12,
  // autoHeight: true,

  // Navigation arrows
  navigation: {
    nextEl: '.our-coaches .custom-swiper-button-next',
    prevEl: '.our-coaches .custom-swiper-button-prev',
  },
  breakpoints: {
    1240: {
      slidesPerView: 6,
    },
    1130: {
      slidesPerView: 5,
    },
    900: {
      slidesPerView: 4,
    },
    669: {
      slidesPerView: 3,
    }
  }
});

const coursesBlocks = document.querySelectorAll('.courses')
if (coursesBlocks.length) {
  coursesBlocks.forEach(block => {
    let titleHeight = 0,
        descHeight = 0
    block.querySelectorAll('.course').forEach(course => {
      const title = course.querySelector('.title'),
            desc = course.querySelector('.description')
      if (title && desc) {
        titleHeight = title.offsetHeight > titleHeight ? title.offsetHeight : titleHeight
        descHeight = desc.offsetHeight > descHeight ? desc.offsetHeight : descHeight
      }
    })
    if (titleHeight && descHeight) {
      block.querySelectorAll('.course').forEach(course => {
        course.querySelector('.title').style.height = titleHeight + "px"
        course.querySelector('.description').style.height = descHeight + "px"
      })
    }
  })
} 

const swiperCustom = document.querySelector('.wp-block-group.swiper')
if (swiperCustom) {
  swiperCustom.querySelector('.wp-block-group__inner-container').classList.add('swiper-wrapper')
  let buttonLeft = document.createElement('div'),
    buttonRight = document.createElement('div')
  buttonLeft.classList.add('custom2-swiper-button-prev')
  buttonRight.classList.add('custom2-swiper-button-next')
  swiperCustom.parentElement.insertBefore(buttonLeft, swiperCustom)
  swiperCustom.parentElement.insertBefore(buttonRight, swiperCustom)
  const swiperRefs = new Swiper('.wp-block-group.swiper', {
    slidesPerView: 1,
    navigation: {
      nextEl: '.custom2-swiper-button-next',
      prevEl: '.custom2-swiper-button-prev',
    },
  })
}

const popupForm = document.querySelector('#kontakt-overlay')
if (popupForm) {
  popupForm.querySelector('.close').addEventListener('click', (e) => {
    e.preventDefault()
    popupForm.style.display = 'none'
  })

  let hashLinks = document.querySelectorAll('a[href="#"]')
  if (hashLinks.length) {
    hashLinks.forEach(link => {
      link.addEventListener('click', e => {
        e.preventDefault()
        popupForm.style.display = 'flex'
      })
    })
  }
}

const menuToggler = document.querySelector('.menu-toggler')
if (menuToggler) {
  menuToggler.addEventListener('click', (e) => {
    e.preventDefault()
    document.body.classList.toggle('mobile-menu-visible')
  })
}